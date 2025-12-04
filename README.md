# WeatherApp

A command-line weather application built with Python that fetches current weather data for any location worldwide.

## Features

- **Location-based weather**: Get weather data for any city, address, or location
- **Geocoding support**: Converts location names to coordinates using Nominatim
- **Current weather data**: Temperature, wind speed, and wind direction
- **Multiple units**: Temperature displayed in both Celsius and Fahrenheit
- **No API key required**: Uses the free Norwegian Meteorological Institute API
- **Command-line interface**: Easy to use from terminal

## Requirements

```
requests
geopy
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd WeatherApp
```

2. Install dependencies:
```bash
pip install requests geopy
```

## Usage

### Basic Usage
```bash
python WeatherApp.py
```
This will show weather for the default location (Selangor, Malaysia).

### Custom Location
```bash
python WeatherApp.py "New York, USA"
python WeatherApp.py "London, UK"
python WeatherApp.py "Tokyo, Japan"
```

## Sample Output

```
Current weather for Selangor, Malaysia:
Temperature: 28.5 °C (83.3 °F)
Wind speed: 3.2 m/s
Wind direction: 180°
```

## How It Works

1. **Location Input**: Takes location from command line argument or uses default
2. **Geocoding**: Uses Nominatim to convert location name to latitude/longitude
3. **Weather API**: Fetches data from api.met.no (Norwegian Meteorological Institute)
4. **Data Processing**: Extracts temperature, wind speed, and direction
5. **Display**: Shows formatted weather information

## API Information

- **Weather API**: [api.met.no](https://api.met.no/)
- **Geocoding**: OpenStreetMap Nominatim service
- **No registration required**: Both services are free to use
- **Rate limits**: Respectful usage with proper User-Agent header

## Error Handling

The application handles various error scenarios:
- Invalid or unknown locations
- Network connectivity issues
- API timeouts and errors
- Missing weather data

## Technical Details

- **Language**: Python 3.x
- **HTTP Client**: requests library
- **Geocoding**: geopy with Nominatim
- **Weather Data**: MET Norway LocationForecast API v2.0
- **Data Format**: JSON response parsing

## License

This project uses free and open APIs:
- MET Norway API (free for non-commercial use)
- OpenStreetMap Nominatim (open data)
