import requests

def get_weather(city):
    """Fetch weather info for a city"""
    api_key = "86307d8c6595fa12e8624c43443ff246"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url).json()
    if response["cod"] == 200:
        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]
        return f"The weather in {city} is {desc} with {temp}°C temperature."
    else:
        return "Sorry, I couldn't fetch the weather."
