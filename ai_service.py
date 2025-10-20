"""
AI service module for analyzing weather data using Groq API.
"""
import os
from groq import Groq
from typing import Dict, Optional
from dotenv import load_dotenv

load_dotenv()


class AIService:
    """Service for generating AI-powered weather recommendations using Groq."""

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")

        self.client = Groq(api_key=api_key)
        self.model = "llama-3.1-8b-instant"

    def analyze_weather(self, weather_data: Dict, city: str) -> str:
        """
        Analyze weather data and provide personalized recommendations.

        Args:
            weather_data: Weather data from OpenWeatherMap API
            city: Name of the city

        Returns:
            AI-generated recommendations as a string
        """
        if "error" in weather_data:
            return f"Unable to analyze weather: {weather_data['error']}"

        try:
            # Extract relevant weather information
            temp = weather_data.get("main", {}).get("temp", 0)
            feels_like = weather_data.get("main", {}).get("feels_like", 0)
            humidity = weather_data.get("main", {}).get("humidity", 0)
            description = weather_data.get("weather", [{}])[0].get("description", "N/A")
            wind_speed = weather_data.get("wind", {}).get("speed", 0)

            # Create prompt for AI analysis
            prompt = f"""
Based on the following weather conditions in {city}, provide personalized recommendations:

Temperature: {temp}°C
Feels like: {feels_like}°C
Condition: {description}
Humidity: {humidity}%
Wind speed: {wind_speed} m/s

Please provide:
1. Clothing recommendations (what to wear)
2. Activity suggestions (indoor/outdoor activities suitable for this weather)
3. Health and comfort tips
4. Any weather-related warnings or precautions

Format as plain text with clear sections. Use simple formatting without markdown.
Keep the response concise, practical, and friendly.
"""

            # Call Groq API
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful weather assistant that provides practical, personalized advice based on weather conditions."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                model=self.model,
                temperature=0.7,
                max_tokens=1024
            )

            return chat_completion.choices[0].message.content

        except Exception as e:
            return f"Error generating recommendations: {str(e)}"

    def get_streaming_analysis(self, weather_data: Dict, city: str):
        """
        Get streaming AI analysis for real-time display.

        Args:
            weather_data: Weather data from OpenWeatherMap API
            city: Name of the city

        Yields:
            Chunks of AI-generated text
        """
        if "error" in weather_data:
            yield f"Unable to analyze weather: {weather_data['error']}"
            return

        try:
            temp = weather_data.get("main", {}).get("temp", 0)
            feels_like = weather_data.get("main", {}).get("feels_like", 0)
            humidity = weather_data.get("main", {}).get("humidity", 0)
            description = weather_data.get("weather", [{}])[0].get("description", "N/A")
            wind_speed = weather_data.get("wind", {}).get("speed", 0)

            prompt = f"""
Based on the following weather conditions in {city}, provide personalized recommendations:

Temperature: {temp}°C
Feels like: {feels_like}°C
Condition: {description}
Humidity: {humidity}%
Wind speed: {wind_speed} m/s

Please provide:
1. Clothing recommendations (what to wear)
2. Activity suggestions (indoor/outdoor activities suitable for this weather)
3. Health and comfort tips
4. Any weather-related warnings or precautions

Format as plain text with clear sections. Use simple formatting without markdown.
Keep the response concise, practical, and friendly.
"""

            stream = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful weather assistant that provides practical, personalized advice based on weather conditions."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                model=self.model,
                temperature=0.7,
                max_tokens=1024,
                stream=True
            )

            for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content

        except Exception as e:
            yield f"Error generating recommendations: {str(e)}"