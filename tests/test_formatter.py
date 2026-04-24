import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.formatter import format_temperature, format_wind, format_humidity, format_city_name

def test_format_temperature_metric():
    assert format_temperature(20.5, "metric") == "20.5°C"

def test_format_temperature_imperial():
    assert format_temperature(68.9, "imperial") == "68.9°F"

def test_format_humidity():
    assert format_humidity(75) == "75%"

def test_format_city_name():
    assert format_city_name("new york") == "New York"
    assert format_city_name("los angeles") == "Los Angeles"

def test_format_wind_metric():
    assert format_wind(5.5, "metric") == "5.5 m/s"
