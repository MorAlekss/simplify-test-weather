import os

def get_api_key():
    if "WEATHER_API_KEY" in os.environ:
        return os.environ["WEATHER_API_KEY"]
    else:
        return None

def get_base_url():
    if "WEATHER_BASE_URL" in os.environ:
        return os.environ["WEATHER_BASE_URL"]
    else:
        return None

def get_timeout():
    if "WEATHER_TIMEOUT" in os.environ:
        return int(os.environ["WEATHER_TIMEOUT"])
    else:
        return 30

UNITS_METRIC = "metric"
UNITS_IMPERIAL = "imperial"
UNITS_KELVIN = "kelvin"
