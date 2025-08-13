from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import os
import requests

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")  # Set in your .env
mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(city: str = None, lat: str = None, lon: str = None) -> str:
    """
    Get weather details of a location.
    You can provide either a city name or latitude & longitude.
    """
    if not API_KEY:
        return "Error: OPENWEATHER_API_KEY not set in environment."

    if city:
        # Search by city name
        url = f"https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }
    elif lat and lon:
        # Search by coordinates
        url = f"https://api.openweathermap.org/data/2.5/weather"
        params = {
            "lat": lat,
            "lon": lon,
            "appid": API_KEY,
            "units": "metric"
        }
    else:
        return "Error: Provide either a city name or both lat and lon."

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code != 200:
        return f"Error: {data.get('message', 'Failed to fetch weather')}"

    weather_desc = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]

    location_name = f"{data['name']}, {data['sys']['country']}"
    return (f"Weather in {location_name}: {weather_desc}, "
            f"Temperature: {temp}°C (feels like {feels_like}°C), "
            f"Humidity: {humidity}%, Wind: {wind_speed} m/s.")

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
