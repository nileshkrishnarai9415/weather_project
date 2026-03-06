import requests

def get_coordinates(city):
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
    response = requests.get(geo_url)
    data = response.json()
    
    if "results" not in data:
        return None
    
    lat = data["results"][0]["latitude"]
    lon = data["results"][0]["longitude"]
    return lat, lon

def get_weather(lat, lon):
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    response = requests.get(weather_url)
    data = response.json()
    
    return data["current_weather"]

city = input("Enter city name: ")

coords = get_coordinates(city)

if coords:
    lat, lon = coords
    weather = get_weather(lat, lon)
    
    print("\n🌤 Weather Report")
    print("Temperature:", weather["temperature"], "°C")
    print("Wind Speed:", weather["windspeed"], "km/h")
    print("Weather Code:", weather["weathercode"])
else:
    print("City not found!")