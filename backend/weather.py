"""
Weather API integration using Open-Meteo (free, no API key required).
Provides real-time weather data for the trip planner feature.
"""

import requests
from datetime import datetime, timedelta


# Open-Meteo Geocoding API (free, no key)
GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
# Open-Meteo Weather Forecast API (free, no key)
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def geocode_city(city_name: str) -> dict | None:
    """
    Convert a city name to latitude/longitude coordinates.
    Returns dict with lat, lon, name, country or None if not found.
    """
    try:
        res = requests.get(GEOCODE_URL, params={
            "name": city_name,
            "count": 1,
            "language": "en",
            "format": "json",
        }, timeout=5)
        data = res.json()

        if "results" in data and data["results"]:
            loc = data["results"][0]
            return {
                "name": loc.get("name"),
                "country": loc.get("country", ""),
                "latitude": loc["latitude"],
                "longitude": loc["longitude"],
            }
    except Exception:
        pass
    return None


def get_weather_forecast(city_name: str, days: int = 5) -> dict | None:
    """
    Get real weather forecast for a city.
    Returns current conditions + daily forecast for the specified days.

    Returns:
        {
            "city": "Paris",
            "country": "France",
            "current": { "temp_c": 15.2, "description": "Partly Cloudy" },
            "daily": [
                { "date": "2026-02-14", "temp_max": 16, "temp_min": 8, "description": "Rainy" },
                ...
            ],
            "summary": "Rainy & Cool (8-16°C)"
        }
    """
    location = geocode_city(city_name)
    if not location:
        return None

    days = min(days, 14)  # Open-Meteo supports up to 16 days

    try:
        res = requests.get(FORECAST_URL, params={
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "daily": "temperature_2m_max,temperature_2m_min,weathercode",
            "current_weather": True,
            "timezone": "auto",
            "forecast_days": days,
        }, timeout=5)
        data = res.json()

        # Parse current weather
        current = data.get("current_weather", {})
        current_desc = _weather_code_to_text(current.get("weathercode", 0))

        # Parse daily forecast
        daily = data.get("daily", {})
        daily_dates = daily.get("time", [])
        daily_max = daily.get("temperature_2m_max", [])
        daily_min = daily.get("temperature_2m_min", [])
        daily_codes = daily.get("weathercode", [])

        forecasts = []
        for i in range(min(len(daily_dates), days)):
            forecasts.append({
                "date": daily_dates[i],
                "temp_max": daily_max[i] if i < len(daily_max) else None,
                "temp_min": daily_min[i] if i < len(daily_min) else None,
                "description": _weather_code_to_text(daily_codes[i] if i < len(daily_codes) else 0),
            })

        # Generate a human-friendly summary
        avg_max = sum(daily_max[:days]) / max(len(daily_max[:days]), 1)
        avg_min = sum(daily_min[:days]) / max(len(daily_min[:days]), 1)
        dominant_weather = _get_dominant_weather(daily_codes[:days])

        summary = f"{dominant_weather} ({avg_min:.0f}-{avg_max:.0f}°C)"

        return {
            "city": location["name"],
            "country": location["country"],
            "current": {
                "temp_c": current.get("temperature"),
                "description": current_desc,
            },
            "daily": forecasts,
            "summary": summary,
        }

    except Exception:
        return None


def _weather_code_to_text(code: int) -> str:
    """Convert WMO weather code to human-readable text."""
    codes = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Foggy",
        48: "Icy Fog",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Dense Drizzle",
        61: "Light Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        66: "Freezing Rain",
        67: "Heavy Freezing Rain",
        71: "Light Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        77: "Snow Grains",
        80: "Light Showers",
        81: "Moderate Showers",
        82: "Violent Showers",
        85: "Light Snow Showers",
        86: "Heavy Snow Showers",
        95: "Thunderstorm",
        96: "Thunderstorm with Hail",
        99: "Thunderstorm with Heavy Hail",
    }
    return codes.get(code, "Unknown")


def _get_dominant_weather(codes: list) -> str:
    """Get the most common weather condition from a list of codes."""
    if not codes:
        return "Variable"

    descriptions = [_weather_code_to_text(c) for c in codes]

    # Simplified grouping
    rainy = sum(1 for c in codes if c in range(51, 68) or c in range(80, 83))
    snowy = sum(1 for c in codes if c in range(71, 78) or c in range(85, 87))
    sunny = sum(1 for c in codes if c in range(0, 2))
    cloudy = sum(1 for c in codes if c in range(2, 4))

    total = len(codes)
    if rainy / total > 0.4:
        return "Rainy & Cool"
    elif snowy / total > 0.3:
        return "Snowy & Cold"
    elif sunny / total > 0.5:
        return "Sunny & Warm"
    elif cloudy / total > 0.4:
        return "Cloudy & Mild"
    else:
        return "Variable / Mixed"
