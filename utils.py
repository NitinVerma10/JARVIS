import requests

def translate(text, dest="en"):
    # No-op; GPT will handle multilingual
    return text

def get_weather(city="Panipat"):
    try:
        return requests.get(f"https://wttr.in/{city}?format=3").text
    except:
        return "Weather unavailable"