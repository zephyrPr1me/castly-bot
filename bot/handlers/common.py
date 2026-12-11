import difflib
import json
from pathlib import Path

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.keyboards.choice_kb import POPULAR_CITIES, make_city_keyboard
from bot.keyboards.keyboard import get_main_menu_keyboard
from bot.services.weather.get_data import WeatherService, build_weather_message
from bot.states.choice_state import ChoiceState
from bot.utils.get_coords import get_city_coords
from bot.utils.i18n import Language, localized_labels, translate
from core.logger import logger

"""Common message handlers for the bot: start, weather flow and quick buttons."""

router = Router()


@router.message(CommandStart())
@logger.catch
async def cmd_start(message: Message, language: Language):
    """Handle the /start command and show the main menu keyboard."""
    await message.answer(
        translate(language, "welcome"),
        reply_markup=get_main_menu_keyboard(language),
    )


@router.message(F.text.in_(localized_labels("menu_weather")))
@logger.catch
async def cmd_get_weather(message: Message, state: FSMContext, language: Language):
    """Start the weather selection flow and set FSM to choosing_city."""
    await message.answer(
        translate(language, "weather_prompt"),
        reply_markup=make_city_keyboard(language),
    )
    await state.set_state(ChoiceState.choosing_city)


@router.message(ChoiceState.choosing_city)
@logger.catch
async def process_city(message: Message, state: FSMContext, language: Language):
    """Process user input when choosing a city.

    The handler performs name lookup (exact and fuzzy), fetches weather via
    `WeatherService` and returns a formatted message back to the user.
    """
    text = (message.text or "").strip()
    if not text:
        await message.answer(translate(language, "enter_city"))
        return

    if text in localized_labels("cancel"):
        await state.clear()
        await message.answer(
            translate(language, "cancelled"),
            reply_markup=get_main_menu_keyboard(language),
        )
        return

    if text == translate(language, "other_city"):
        await message.answer(translate(language, "enter_city_example"))
        return

    # try exact lookup
    coords = get_city_coords(text)
    city_name = text

    if not coords:
        # try case-insensitive direct match and fuzzy suggestions
        coords_file = Path(__file__).resolve().parent.parent / "utils" / "coords.json"
        try:
            data = json.loads(coords_file.read_text(encoding="utf-8"))
            names = list(data.get("coords", {}).keys())
        except Exception:
            names = []

        # case-insensitive exact
        match = next((n for n in names if n.lower() == text.lower()), None)
        if match:
            coords = data["coords"][match]
            city_name = match
        else:
            close = difflib.get_close_matches(text, names, n=3, cutoff=0.6)
            if close:
                await message.answer(
                    translate(
                        language,
                        "city_not_found_suggestions",
                        city=text,
                        suggestions=", ".join(close),
                    ),
                    reply_markup=make_city_keyboard(language),
                )
                return
            else:
                await message.answer(
                    translate(language, "city_not_found", city=text),
                    reply_markup=make_city_keyboard(language),
                )
                return

    # fetch weather
    weather_service = WeatherService()
    lat, lon = coords["lat"], coords["lon"]
    report = await weather_service.get_weather(lat, lon)
    await weather_service.close()

    if report:
        header = f"<b>📍 {city_name}</b> — {lat}, {lon}\n\n"
        weather_message = build_weather_message(report, language)
        await message.answer(header + weather_message, parse_mode="HTML")
    else:
        await message.answer(translate(language, "weather_failed"))

    await state.clear()


@logger.catch
async def _fetch_and_send_weather(
    message: Message, city_name: str, language: Language
):
    """Helper that looks up coordinates for `city_name` and sends weather.

    This is used by quick-button handlers to avoid duplicating fetch logic.
    """
    coords = get_city_coords(city_name)
    used_name = city_name

    if not coords:
        # try case-insensitive lookup
        coords_file = Path(__file__).resolve().parent.parent / "utils" / "coords.json"
        try:
            data = json.loads(coords_file.read_text(encoding="utf-8"))
            names = list(data.get("coords", {}).keys())
        except Exception:
            names = []

        match = next((n for n in names if n.lower() == city_name.lower()), None)
        if match:
            coords = data["coords"][match]
            used_name = match

    if not coords:
        await message.answer(translate(language, "coordinates_not_found"))
        return

    weather_service = WeatherService()
    lat, lon = coords["lat"], coords["lon"]
    report = await weather_service.get_weather(lat, lon)
    await weather_service.close()

    if report:
        header = f"<b>📍 {used_name}</b> — {lat}, {lon}\n\n"
        weather_message = build_weather_message(report, language)
        await message.answer(header + weather_message, parse_mode="HTML")
    else:
        await message.answer(translate(language, "weather_failed"))


@router.message(F.text.in_(set(POPULAR_CITIES)))
@logger.catch
async def quick_city_click(message: Message, language: Language):
    """Handle presses of popular city quick-buttons from the main keyboard."""
    text = (message.text or "").strip()
    await _fetch_and_send_weather(message, text, language)


@router.message(F.text.in_(localized_labels("cancel")))
@logger.catch
async def cancel_any(message: Message, state: FSMContext, language: Language):
    """Handle 'Cancel' from any state: clear FSM and show main menu."""
    await state.clear()
    await message.answer(
        translate(language, "cancelled"),
        reply_markup=get_main_menu_keyboard(language),
    )


@router.message(Command("help"))
async def cmd_help(message: Message, language: Language):
    """Show a short help text listing available commands."""
    await message.answer(translate(language, "language_command"))
