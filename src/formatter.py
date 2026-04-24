def format_temperature(temp, units):
    if units == "metric":
        result = str(round(temp, 1)) + "°C"
    elif units == "imperial":
        result = str(round(temp, 1)) + "°F"
    elif units == "kelvin":
        result = str(round(temp, 1)) + "K"
    else:
        result = str(round(temp, 1)) + "°?"
    return result

def format_wind(speed, units):
    if units == "metric":
        result = str(round(speed, 1)) + " m/s"
    elif units == "imperial":
        result = str(round(speed, 1)) + " mph"
    elif units == "kelvin":
        result = str(round(speed, 1)) + " m/s"
    else:
        result = str(round(speed, 1)) + " ?"
    return result

def format_humidity(humidity):
    return str(humidity) + "%"

def format_pressure(pressure):
    return str(round(pressure, 1)) + " hPa"

def format_city_name(name):
    words = name.split(" ")
    result = []
    for word in words:
        if len(word) > 0:
            result.append(word[0].upper() + word[1:].lower())
    return " ".join(result)
