"""Fetch multi-day hourly and daily forecast data from Open-Meteo."""
from __future__ import annotations

import time
from dataclasses import dataclass

import httpx

from core.logger import logger

BASE_URL = "https://api.open-meteo.com/v1/forecast"


@dataclass
class HourlyForecast:
    """168 hours (7 days) of hourly weather data."""

    times: list[str]
    temperature: list[float]
    windspeed: list[float]
    precipitation: list[float]
    weathercode: list[int]


@dataclass
class DailyForecast:
    """7-day daily weather summary."""

    dates: list[str]
    temp_max: list[float]
    temp_min: list[float]
    precipitation: list[float]
    windspeed_max: list[float]


@dataclass
class ForecastBundle:
    hourly: HourlyForecast
    daily: DailyForecast


# Simple in-memory cache: (lat, lon) -> (timestamp, ForecastBundle)
_cache: dict[tuple[float, float], tuple[float, ForecastBundle]] = {}
_CACHE_TTL = 300  # seconds


async def get_forecast(lat: float, lon: float) -> ForecastBundle | None:
    """Fetch a 7-day forecast for the given coordinates.

    Returns a cached result if one exists and is under 5 minutes old.
    Returns ``None`` on any network or parse error.
    """
    key = (round(lat, 4), round(lon, 4))
    item = _cache.get(key)
    if item and (time.monotonic() - item[0]) < _CACHE_TTL:
        logger.debug("Forecast cache hit for {}, {}", lat, lon)
        return item[1]

    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,windspeed_10m,precipitation,weathercode",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,windspeed_10m_max",
        "forecast_days": 7,
        "timezone": "auto",
    }

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            logger.info("Fetching 7-day forecast for {}, {}", lat, lon)
            response = await client.get(BASE_URL, params=params)
            response.raise_for_status()
            data = response.json()

        h = data["hourly"]
        hourly = HourlyForecast(
            times=h["time"],
            temperature=h["temperature_2m"],
            windspeed=h["windspeed_10m"],
            precipitation=h["precipitation"],
            weathercode=h["weathercode"],
        )

        d = data["daily"]
        daily = DailyForecast(
            dates=d["time"],
            temp_max=d["temperature_2m_max"],
            temp_min=d["temperature_2m_min"],
            precipitation=d["precipitation_sum"],
            windspeed_max=d["windspeed_10m_max"],
        )

        bundle = ForecastBundle(hourly=hourly, daily=daily)
        _cache[key] = (time.monotonic(), bundle)
        return bundle

    except (httpx.HTTPError, KeyError, Exception) as exc:
        logger.error("Failed to fetch forecast for {}, {}: {}", lat, lon, exc)
        return None
