import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import get_api_key, get_base_url, get_timeout
from src.weather import get_weather, load_cache, save_cache
from src.formatter import format_temperature, format_wind, format_humidity, format_city_name

def main():
    if len(sys.argv) < 2:
        print("Usage: weather <city> [--units metric|imperial|kelvin]")
        sys.exit(1)

    city = sys.argv[1]

    units = "metric"
    if "--units" in sys.argv:
        idx = sys.argv.index("--units")
        if idx + 1 < len(sys.argv):
            units = sys.argv[idx + 1]

    api_key = get_api_key()
    base_url = get_base_url()
    timeout = get_timeout()

    if not api_key:
        print("Error: WEATHER_API_KEY not set")
        sys.exit(1)

    if not base_url:
        base_url = "https://api.openweathermap.org/data/2.5"

    cached = load_cache(city)
    if cached:
        data = cached
    else:
        data = get_weather(city, api_key, base_url, timeout)
        if data:
            save_cache(city, data)

    if not data:
        print("Error: Could not fetch weather for " + city)
        sys.exit(1)

    city_name = format_city_name(data.get("name", city))
    temp = data.get("main", {}).get("temp", 0)
    feels_like = data.get("main", {}).get("feels_like", 0)
    humidity = data.get("main", {}).get("humidity", 0)
    wind_speed = data.get("wind", {}).get("speed", 0)
    description = data.get("weather", [{}])[0].get("description", "unknown")

    print("Weather in " + city_name + ":")
    print("  Temperature: " + format_temperature(temp, units))
    print("  Feels like:  " + format_temperature(feels_like, units))
    print("  Humidity:    " + format_humidity(humidity))
    print("  Wind:        " + format_wind(wind_speed, units))
    print("  Conditions:  " + description)

if __name__ == "__main__":
    main()
