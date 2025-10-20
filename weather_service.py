"""
Weather service module for fetching data from OpenWeatherMap API.
"""
import os
import requests
from typing import Dict, Optional, List
from dotenv import load_dotenv

load_dotenv()


class WeatherService:
    """Service for fetching weather data from OpenWeatherMap API."""

    WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
    GEOCODING_URL = "http://api.openweathermap.org/geo/1.0/direct"

    def __init__(self):
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        if not self.api_key:
            raise ValueError("OPENWEATHER_API_KEY not found in environment variables")

    def geocode_city(self, city: str, limit: int = 5) -> List[Dict]:
        """
        Convert city name to geographical coordinates using Geocoding API.

        Args:
            city: Name of the city (can include state/country, e.g., "London,GB")
            limit: Maximum number of locations to return

        Returns:
            List of location dictionaries with lat, lon, name, country, etc.
        """
        params = {
            "q": city,
            "limit": limit,
            "appid": self.api_key
        }

        try:
            response = requests.get(self.GEOCODING_URL, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return [{"error": str(e)}]

    def get_weather_by_coords(self, lat: float, lon: float, units: str = "metric") -> Optional[Dict]:
        """
        Fetch current weather data using geographical coordinates.

        Args:
            lat: Latitude
            lon: Longitude
            units: Unit system (metric, imperial, or standard)

        Returns:
            Dictionary containing weather data or None if request fails
        """
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key,
            "units": units
        }

        try:
            response = requests.get(self.WEATHER_URL, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}

    def get_weather(self, city: str, units: str = "metric") -> Optional[Dict]:
        """
        Fetch current weather data for a given city using geocoding.

        Args:
            city: Name of the city
            units: Unit system (metric, imperial, or standard)

        Returns:
            Dictionary containing weather data or None if request fails
        """
        # First, geocode the city to get coordinates
        locations = self.geocode_city(city, limit=1)

        if not locations or "error" in locations[0]:
            error_msg = locations[0].get("error", "City not found") if locations else "City not found"
            return {"error": error_msg, "cod": "404", "message": error_msg}

        # Use the first (most relevant) location
        location = locations[0]
        lat = location.get("lat")
        lon = location.get("lon")

        if lat is None or lon is None:
            return {"error": "Invalid coordinates received", "cod": "404", "message": "Invalid coordinates"}

        # Get weather data using coordinates
        return self.get_weather_by_coords(lat, lon, units)

    def format_weather_data(self, data: Dict) -> str:
        """
        Format weather data into a readable string.

        Args:
            data: Weather data dictionary from API

        Returns:
            Formatted string with weather information
        """
        if "error" in data:
            return f"Error fetching weather: {data['error']}"

        try:
            city = data.get("name", "Unknown")
            country = data.get("sys", {}).get("country", "")
            temp = data.get("main", {}).get("temp", 0)
            feels_like = data.get("main", {}).get("feels_like", 0)
            humidity = data.get("main", {}).get("humidity", 0)
            description = data.get("weather", [{}])[0].get("description", "N/A")
            wind_speed = data.get("wind", {}).get("speed", 0)

            formatted = f"""
Location: {city}, {country}
Temperature: {temp}°C
Feels like: {feels_like}°C
Condition: {description.capitalize()}
Humidity: {humidity}%
Wind speed: {wind_speed} m/s
"""
            return formatted.strip()
        except (KeyError, IndexError) as e:
            return f"Error parsing weather data: {str(e)}"
