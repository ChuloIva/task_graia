"""
Weather AI Advisor - Interactive TUI Application
Combines weather data with AI-powered recommendations.
"""
import asyncio
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Header, Footer, Input, Button, Static, LoadingIndicator
from textual.binding import Binding
from textual import work
from weather_service import WeatherService
from ai_service import AIService


class WeatherDisplay(Static):
    """Widget for displaying weather information."""
    pass


class RecommendationDisplay(Static):
    """Widget for displaying AI recommendations."""
    pass


class WeatherAIApp(App):
    """Interactive TUI application for weather analysis and recommendations."""

    CSS = """
    Screen {
        background: $surface;
    }

    Header {
        background: $primary;
        color: $text;
    }

    Footer {
        background: $primary;
    }

    #input-container {
        height: 6;
        padding: 0 1;
        margin: 1;
        background: $panel;
        border: solid $primary;
    }

    #city-input {
        width: 70%;
        margin-right: 1;
    }

    #get-weather-btn {
        width: auto;
        min-width: 16;
    }

    #weather-container {
        height: 12;
        padding: 1;
        margin: 1;
        background: $panel;
        border: solid $primary;
    }

    #recommendations-container {
        height: auto;
        padding: 1;
        margin: 1;
        background: $panel;
        border: solid $secondary;
    }

    WeatherDisplay {
        height: 100%;
        padding: 1;
        color: $text;
    }

    RecommendationDisplay {
        height: auto;
        min-height: 15;
        padding: 1;
        color: $text;
    }

    #status {
        height: auto;
        padding: 0 1;
        margin: 1;
        background: $panel;
        color: $accent;
        text-align: center;
    }

    LoadingIndicator {
        height: 3;
        padding: 1;
    }

    .error {
        color: $error;
    }

    .success {
        color: $success;
    }
    """

    BINDINGS = [
        Binding("q", "quit", "Quit", priority=True),
        Binding("ctrl+c", "quit", "Quit", show=False),
        ("escape", "quit", "Quit"),
    ]

    def __init__(self):
        super().__init__()
        self.weather_service = None
        self.ai_service = None

    def compose(self) -> ComposeResult:
        """Compose the UI layout."""
        yield Header(show_clock=True)

        with Container(id="input-container"):
            with Horizontal():
                yield Input(
                    placeholder="Enter city name (e.g., London, Tokyo, New York)",
                    id="city-input"
                )
                yield Button("Get Weather & Advice", variant="primary", id="get-weather-btn")

        yield Static("", id="status")

        with Container(id="weather-container"):
            yield Static("Weather Data", classes="section-title")
            yield WeatherDisplay("Enter a city name to get weather information...", id="weather-display")

        with Container(id="recommendations-container"):
            yield Static("AI Recommendations", classes="section-title")
            yield RecommendationDisplay("Weather recommendations will appear here...", id="recommendations-display")

        yield Footer()

    def on_mount(self) -> None:
        """Initialize services when app is mounted."""
        try:
            self.weather_service = WeatherService()
            self.ai_service = AIService()
            self.update_status("Ready! Enter a city name and press Enter or click the button.", "success")
        except ValueError as e:
            self.update_status(f"Configuration Error: {str(e)}", "error")
            self.query_one("#get-weather-btn").disabled = True

    def on_input_submitted(self, event: Input.Submitted) -> None:
        """Handle Enter key in input field."""
        if event.input.id == "city-input":
            self.fetch_weather_and_recommendations()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button press."""
        if event.button.id == "get-weather-btn":
            self.fetch_weather_and_recommendations()

    def update_status(self, message: str, status_type: str = "info") -> None:
        """Update the status message."""
        status = self.query_one("#status", Static)
        status.update(message)
        status.remove_class("error", "success")
        if status_type in ["error", "success"]:
            status.add_class(status_type)

    @work(exclusive=True)
    async def fetch_weather_and_recommendations(self) -> None:
        """Fetch weather data and AI recommendations."""
        city_input = self.query_one("#city-input", Input)
        city = city_input.value.strip()

        if not city:
            self.update_status("Please enter a city name.", "error")
            return

        if not self.weather_service or not self.ai_service:
            self.update_status("Services not initialized. Check your API keys.", "error")
            return

        # Disable input during processing
        city_input.disabled = True
        self.query_one("#get-weather-btn").disabled = True

        # Show loading status
        self.update_status(f"Fetching weather data for {city}...")
        weather_display = self.query_one("#weather-display", WeatherDisplay)
        weather_display.update("Loading weather data...")

        # Fetch weather data
        weather_data = await asyncio.to_thread(
            self.weather_service.get_weather,
            city
        )

        if "error" in weather_data or "cod" in weather_data and weather_data["cod"] != 200:
            error_msg = weather_data.get("message", weather_data.get("error", "Unknown error"))
            self.update_status(f"Error: {error_msg}", "error")
            weather_display.update(f"Failed to fetch weather data: {error_msg}")
            city_input.disabled = False
            self.query_one("#get-weather-btn").disabled = False
            return

        # Display weather data
        formatted_weather = self.weather_service.format_weather_data(weather_data)
        weather_display.update(formatted_weather)

        # Show AI analysis status
        self.update_status("Generating AI recommendations...")
        recommendations_display = self.query_one("#recommendations-display", RecommendationDisplay)
        recommendations_display.update("Analyzing weather data and generating recommendations...")

        # Get AI recommendations with streaming
        full_recommendation = ""
        try:
            async for chunk in self.stream_recommendations(weather_data, city):
                full_recommendation += chunk
                # Debug: log the content
                self.log(f"Chunk received: {chunk}")
                self.log(f"Full recommendation length: {len(full_recommendation)}")
                self.log(f"Content preview: {full_recommendation[:100]}...")
                recommendations_display.update(full_recommendation)
                await asyncio.sleep(0.01)  # Small delay to allow UI to update
        except Exception as e:
            error_msg = f"Error generating recommendations: {str(e)}"
            self.log(f"AI Error: {str(e)}")
            recommendations_display.update(error_msg)
            self.update_status(f"AI Error: {str(e)}", "error")
            city_input.disabled = False
            self.query_one("#get-weather-btn").disabled = False
            return

        # Re-enable input
        self.update_status(f"Successfully retrieved weather and recommendations for {city}!", "success")
        city_input.disabled = False
        self.query_one("#get-weather-btn").disabled = False
        city_input.focus()

    async def stream_recommendations(self, weather_data, city):
        """Stream AI recommendations."""
        for chunk in self.ai_service.get_streaming_analysis(weather_data, city):
            yield chunk


def main():
    """Run the application."""
    app = WeatherAIApp()
    app.run()


if __name__ == "__main__":
    main()
