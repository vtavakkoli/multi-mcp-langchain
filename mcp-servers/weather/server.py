# server_weather.py
import requests
from fastmcp import FastMCP

mcp = FastMCP("mcp-weather")


def _get_geo_data(city: str):
    """Resolve city name to coordinates using open-meteo geocoding."""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    try:
        res = requests.get(
            url,
            params={"name": city, "count": 1, "language": "en", "format": "json"},
            timeout=10,
        )
        res.raise_for_status()
        data = res.json()
        if not data.get("results"):
            return {"error": f"Location '{city}' not found."}
        return data["results"][0]
    except Exception as e:
        return {"error": str(e)}


@mcp.tool
def get_weather(city: str) -> dict:
    """
    Gets current weather (temperature, humidity, wind, condition_code) for a city.
    Uses open-meteo.com.
    """
    geo = _get_geo_data(city)
    if isinstance(geo, dict) and "error" in geo:
        return geo

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": geo["latitude"],
        "longitude": geo["longitude"],
        "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
        "current_units": "auto",
    }
    try:
        res = requests.get(url, params=params, timeout=10)
        res.raise_for_status()
        data = res.json()
        curr = data["current"]
        units = data["current_units"]
        return {
            "location": f"{geo['name']}, {geo['country']}",
            "temperature": f"{curr['temperature_2m']} {units['temperature_2m']}",
            "humidity": f"{curr['relative_humidity_2m']} {units['relative_humidity_2m']}",
            "condition_code": curr["weather_code"],
            "wind": f"{curr['wind_speed_10m']} {units['wind_speed_10m']}",
        }
    except Exception as e:
        return {"error": f"Weather Error: {str(e)}"}


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
