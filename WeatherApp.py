import json
import sys
import requests
import geopy
from geopy.geocoders import Nominatim

# Take an address string from the command-line input, otherwise use San Francisco as a default.
if len(sys.argv) > 1:
    place_string = sys.argv[1]
else:
    place_string = "Selangor, Malaysia"

try:
    geolocator = Nominatim(user_agent="HTG")
    location = geolocator.geocode(place_string)
    if location is None:
        print(f"Couldn't find location for '{place_string}'")
        sys.exit(1)
except geopy.exc.GeocoderQueryError as err:
    print("Couldn't get location:", err)
    sys.exit(1)

# Use api.met.no (Norwegian Meteorological Institute) for current weather (no API key required)
# api.met.no requires a descriptive User-Agent header per their usage policy.
url = f"https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={location.latitude}&lon={location.longitude}"
headers = {
    "User-Agent": "WeatherApp/1.0 (github.com/yourproject; contact@example.com)"
}

try:
    result = requests.get(url, headers=headers, timeout=30, verify=False)
    result.raise_for_status()
except requests.ConnectionError as err:
    print(f"Couldn't connect to api.met.no: {err}")
    print("Please check your internet connection or firewall settings.")
    sys.exit(1)
except requests.Timeout:
    print("Request timed out. Please try again.")
    sys.exit(1)
except requests.RequestException as err:
    print("API request error:", err)
    sys.exit(1)

data = result.json()
timeseries = data.get('properties', {}).get('timeseries', [])
if not timeseries:
    print('No forecast timeseries returned from api.met.no.')
    sys.exit(1)

# The first timeseries entry is the nearest time; temperature/wind are under 'instant.details'
first = timeseries[0]
details = first.get('data', {}).get('instant', {}).get('details', {})
temp_c = details.get('air_temperature')
temp_f = (temp_c * 9/5 + 32) if temp_c is not None else None
windspeed = details.get('wind_speed')
winddir = details.get('wind_from_direction')

print(f"Current weather for {location.address}:")
if temp_c is not None:
    print(f"Temperature: {temp_c} °C ({temp_f:.1f} °F)")
else:
    print("Temperature: N/A")
print("Wind speed:", windspeed, "m/s")
print("Wind direction:", f"{winddir}°" if winddir is not None else "N/A")