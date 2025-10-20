"""
Example/Test script to demonstrate the Weather AI Advisor functionality.
Run this to test the APIs before using the full TUI app.
"""
import os
from weather_service import WeatherService
from ai_service import AIService


def test_weather_service():
    """Test the weather service with geocoding."""
    print("=" * 60)
    print("Testing Weather Service")
    print("=" * 60)

    try:
        weather_service = WeatherService()
        print("✓ Weather service initialized successfully")
    except ValueError as e:
        print(f"✗ Error initializing weather service: {e}")
        return False

    # Test geocoding
    print("\n--- Testing Geocoding API ---")
    test_cities = ["London", "Tokyo", "New York", "Paris,FR"]

    for city in test_cities:
        print(f"\nGeocoding: {city}")
        locations = weather_service.geocode_city(city, limit=3)

        if locations and "error" not in locations[0]:
            print(f"  Found {len(locations)} location(s):")
            for i, loc in enumerate(locations, 1):
                name = loc.get("name", "Unknown")
                country = loc.get("country", "?")
                state = loc.get("state", "")
                lat = loc.get("lat", 0)
                lon = loc.get("lon", 0)
                state_info = f", {state}" if state else ""
                print(f"  {i}. {name}, {country}{state_info} (lat: {lat:.2f}, lon: {lon:.2f})")
        else:
            print(f"  ✗ Error: {locations[0].get('error', 'Unknown error')}")

    # Test weather fetching
    print("\n--- Testing Weather API ---")
    test_city = "London"
    print(f"\nFetching weather for: {test_city}")

    weather_data = weather_service.get_weather(test_city)

    if weather_data and "error" not in weather_data:
        print("✓ Weather data retrieved successfully")
        print("\n" + weather_service.format_weather_data(weather_data))
        return weather_data
    else:
        print(f"✗ Error: {weather_data.get('message', weather_data.get('error', 'Unknown error'))}")
        return None


def test_ai_service(weather_data):
    """Test the AI service with weather data."""
    print("\n" + "=" * 60)
    print("Testing AI Service")
    print("=" * 60)

    if not weather_data:
        print("✗ Skipping AI test (no weather data available)")
        return False

    try:
        ai_service = AIService()
        print("✓ AI service initialized successfully")
    except ValueError as e:
        print(f"✗ Error initializing AI service: {e}")
        return False

    print("\n--- Testing AI Analysis ---")
    print("Generating recommendations (this may take a few seconds)...\n")

    try:
        recommendations = ai_service.analyze_weather(weather_data, "London")
        print("✓ Recommendations generated successfully")
        print("\n" + "-" * 60)
        print(recommendations)
        print("-" * 60)
        return True
    except Exception as e:
        print(f"✗ Error generating recommendations: {e}")
        return False


def main():
    """Run all tests."""
    print("\n🌤️  Weather AI Advisor - Test Script\n")

    # Check environment variables
    print("Checking environment variables...")
    openweather_key = os.getenv("OPENWEATHER_API_KEY")
    groq_key = os.getenv("GROQ_API_KEY")

    if not openweather_key:
        print("✗ OPENWEATHER_API_KEY not found in environment")
        print("  Please create a .env file with your API keys")
        return

    if not groq_key:
        print("✗ GROQ_API_KEY not found in environment")
        print("  Please create a .env file with your API keys")
        return

    print("✓ Environment variables found\n")

    # Run tests
    weather_data = test_weather_service()

    if weather_data:
        test_ai_service(weather_data)

    print("\n" + "=" * 60)
    print("Tests completed!")
    print("=" * 60)
    print("\nIf all tests passed, you can now run the full TUI app:")
    print("  python app.py")


if __name__ == "__main__":
    main()