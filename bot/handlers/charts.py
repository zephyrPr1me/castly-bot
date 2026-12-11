"""Handlers for the /chart command and the chart-selection FSM flow."""
from __future__ import annotations

import difflib
import json
from pathlib import Path

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import BufferedInputFile, Message

from bot.keyboards.chart_kb import CHART_BUTTON_MAP, get_chart_type_keyboard
from bot.keyboards.choice_kb import city_keyboard
from bot.keyboards.keyboard import get_main_menu_keyboard
from bot.services.charts.builder import render_chart
from bot.services.weather.forecast import get_forecast
from bot.states.chart_state import ChartState
from bot.utils.get_coords import get_city_coords
from core.logger import logger

router = Router()

_COORDS_FILE = Path(__file__).resolve().parent.parent / "utils" / "coords.json"


def _resolve_city(text: str) -> tuple[dict | None, str]:
    """Return (coords_dict, canonical_name) for *text*, or (None, text) if not found."""
    coords = get_city_coords(text)
    if coords:
        return coords, text

    # Case-insensitive and fuzzy fallback
    try:
        data = json.loads(_COORDS_FILE.read_text(encoding="utf-8"))
        city_map: dict = data.get("coords", {})
        names = list(city_map.keys())
    except Exception:
        return None, text

    match = next((n for n in names if n.lower() == text.lower()), None)
    if match:
        return city_map[match], match

    return None, text


def _fuzzy_suggestions(text: str) -> list[str]:
    try:
        data = json.loads(_COORDS_FILE.read_text(encoding="utf-8"))
        names = list(data.get("coords", {}).keys())
        return difflib.get_close_matches(text, names, n=3, cutoff=0.6)
    except Exception:
        return []


# ---------------------------------------------------------------------------
# Entry point: /chart command or "📈 Charts" button
# ---------------------------------------------------------------------------


@router.message(Command("chart"))
@router.message(F.text == "📈 Charts")
@logger.catch
async def cmd_chart(message: Message, state: FSMContext):
    """Start the chart flow: ask the user to pick a city."""
    await message.answer(
        "Choose a city or type a city name in English:",
        reply_markup=city_keyboard,
    )
    await state.set_state(ChartState.choosing_city)


# ---------------------------------------------------------------------------
# Step 1: city selection
# ---------------------------------------------------------------------------


@router.message(ChartState.choosing_city)
@logger.catch
async def chart_choose_city(message: Message, state: FSMContext):
    text = (message.text or "").strip()

    if text == "Cancel":
        await state.clear()
        await message.answer("Cancelled.", reply_markup=get_main_menu_keyboard())
        return

    if text == "Other city":
        await message.answer("Enter the city name in English (e.g. Berlin):")
        return

    coords, city_name = _resolve_city(text)

    if not coords:
        suggestions = _fuzzy_suggestions(text)
        if suggestions:
            await message.answer(
                f"City '{text}' not found. Did you mean: {', '.join(suggestions)}?\n"
                "Please enter the exact name or choose from the list.",
                reply_markup=city_keyboard,
            )
        else:
            await message.answer(
                f"City '{text}' not found. Try a different name.",
                reply_markup=city_keyboard,
            )
        return

    await state.update_data(city=city_name, lat=coords["lat"], lon=coords["lon"])
    await message.answer(
        f"📍 <b>{city_name}</b>\n\nWhich chart would you like to see?",
        parse_mode="HTML",
        reply_markup=get_chart_type_keyboard(),
    )
    await state.set_state(ChartState.choosing_chart)


# ---------------------------------------------------------------------------
# Step 2: chart type selection
# ---------------------------------------------------------------------------


@router.message(ChartState.choosing_chart)
@logger.catch
async def chart_choose_type(message: Message, state: FSMContext):
    text = (message.text or "").strip()

    if text == "Cancel":
        await state.clear()
        await message.answer("Cancelled.", reply_markup=get_main_menu_keyboard())
        return

    chart_type = CHART_BUTTON_MAP.get(text)
    if not chart_type:
        await message.answer(
            "Please choose one of the options from the keyboard.",
            reply_markup=get_chart_type_keyboard(),
        )
        return

    data = await state.get_data()
    city: str = data["city"]
    lat: float = data["lat"]
    lon: float = data["lon"]

    await message.answer(f"⏳ Fetching forecast and rendering chart…")

    forecast = await get_forecast(lat, lon)
    if not forecast:
        await state.clear()
        await message.answer(
            "Failed to retrieve forecast data. Please try again later.",
            reply_markup=get_main_menu_keyboard(),
        )
        return

    try:
        png_bytes = await render_chart(chart_type, city, forecast.hourly, forecast.daily)
    except Exception:
        logger.exception("Chart rendering failed for city={} type={}", city, chart_type)
        await state.clear()
        await message.answer(
            "Failed to render the chart. Please try again later.",
            reply_markup=get_main_menu_keyboard(),
        )
        return

    caption = f"📊 {text} — <b>{city}</b> (7-day forecast)"
    await message.answer_photo(
        photo=BufferedInputFile(png_bytes, filename=f"chart_{city}_{chart_type}.png"),
        caption=caption,
        parse_mode="HTML",
        reply_markup=get_main_menu_keyboard(),
    )
    await state.clear()
