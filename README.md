n# Weather AI Advisor

An interactive TUI (Text User Interface) application that combines real-time weather data with AI-powered recommendations. Get weather information for any city and receive personalized advice on clothing, activities, and health tips.

## Features

- **Real-time Weather Data**: Fetches current weather information from OpenWeatherMap API
- **Smart City Search**: Uses OpenWeatherMap Geocoding API for accurate city name resolution
- **AI-Powered Recommendations**: Uses Groq's LLM (Llama 3.3) to analyze weather and provide personalized advice
- **Interactive TUI**: Beautiful, modern terminal interface built with Textual
- **Streaming Responses**: AI recommendations appear in real-time as they're generated
- **Comprehensive Advice**: Get suggestions for:
  - Clothing recommendations
  - Indoor/outdoor activity ideas
  - Health and comfort tips
  - Weather-related precautions

## Prerequisites

- Python 3.8 or higher
- OpenWeatherMap API key (free tier: 1000 calls/day)
- Groq API key (free tier available)

## Installation

1. **Clone or download this repository**

2. **Create a virtual environment** (recommended):
```bash
python -m venv venv

# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Set up API keys**:

   a. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

   b. Edit `.env` and add your API keys:
   ```
   OPENWEATHER_API_KEY=your_openweathermap_api_key_here
   GROQ_API_KEY=your_groq_api_key_here
   ```

### Getting API Keys

#### OpenWeatherMap API Key

1. Go to [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Navigate to API keys section
4. Copy your API key
5. Free tier includes 1,000 API calls per day

#### Groq API Key

1. Go to [Groq Console](https://console.groq.com/)
2. Sign up for a free account
3. Navigate to API Keys section
4. Create a new API key
5. Copy your API key
6. Free tier includes generous usage limits

## Usage

### Running the Application

Simply run:
```bash
python app.py
```

### Using the TUI

1. **Enter a city name** in the input field
   - Simple city names: "London", "Tokyo", "Paris"
   - With country code for precision: "London,GB", "Paris,FR"
   - With state and country (US cities): "Portland,OR,US"
2. **Press Enter** or click the "Get Weather & Advice" button
3. **View weather data** in the top panel
4. **Read AI recommendations** in the bottom panel (streams in real-time)

The app uses OpenWeatherMap's Geocoding API to accurately resolve city names, so you can enter cities in various formats and the system will find the best match.

### Keyboard Shortcuts

- `Enter` - Submit city name and fetch data
- `q` or `Esc` - Quit application
- `Ctrl+C` - Force quit

## Example Output

When you enter a city, you'll see:

**Weather Data:**
```
Location: London, GB
Temperature: 12°C
Feels like: 10°C
Condition: Light rain
Humidity: 76%
Wind speed: 4.5 m/s
```

**AI Recommendations:**
```
Based on the current weather conditions in London, here are my recommendations:

1. CLOTHING RECOMMENDATIONS:
   - Wear a waterproof jacket or raincoat
   - Layer with a warm sweater underneath
   - Bring an umbrella
   - Wear closed-toe shoes or waterproof boots

2. ACTIVITY SUGGESTIONS:
   - Visit museums like the British Museum or Natural History Museum
   - Explore covered markets like Borough Market
   - Enjoy afternoon tea at a cozy cafe
   - If venturing outside, keep walks short

3. HEALTH & COMFORT TIPS:
   - Stay hydrated despite the cool weather
   - The humidity might make it feel colder than it is
   - Consider carrying tissues for potential runny nose

4. PRECAUTIONS:
   - Roads may be slippery - walk carefully
   - Plan indoor backup activities
   - Allow extra time for travel
```

## Project Structure

```
Task Graia/
├── app.py                 # Main TUI application
├── weather_service.py     # OpenWeatherMap API integration
├── ai_service.py          # Groq AI integration
├── requirements.txt       # Python dependencies
├── .env                   # Your API keys (create from .env.example)
├── .env.example          # Template for environment variables
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Technologies Used

- **Textual** - Modern TUI framework for Python
- **OpenWeatherMap API** - Real-time weather data
- **Groq API** - Fast LLM inference with Llama 3.1 8b
- **Requests** - HTTP library for API calls


