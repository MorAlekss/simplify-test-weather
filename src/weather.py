import json
import os

def load_cache(city):
    cache_file = "weather_cache.json"
    if os.path.exists(cache_file):
        with open(cache_file, "r") as f:
            cache = json.load(f)
        if city in cache:
            return cache[city]
    return None

def save_cache(city, data):
    cache_file = "weather_cache.json"
    if os.path.exists(cache_file):
        with open(cache_file, "r") as f:
            cache = json.load(f)
    else:
        cache = {}
    cache[city] = data
    with open(cache_file, "w") as f:
        json.dump(cache, f)

def get_weather(city, api_key, base_url, timeout=30):
    import urllib.request
    url = base_url + "/weather?q=" + city + "&appid=" + api_key
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception:
        return None

def get_forecast(city, api_key, base_url, timeout=30, days=5):
    import urllib.request
    url = base_url + "/forecast?q=" + city + "&appid=" + api_key + "&cnt=" + str(days)
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception:
        return None

def get_air_quality(lat, lon, api_key, base_url, timeout=30):
    import urllib.request
    url = base_url + "/air_pollution?lat=" + str(lat) + "&lon=" + str(lon) + "&appid=" + api_key
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception:
        return None
