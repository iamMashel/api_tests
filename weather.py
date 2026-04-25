import requests
import json
import os
from dotenv import load_dotenv


# -----------------------
# CONFIG
# -----------------------
load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FILE_PATH = "weather.json"


# -----------------------
# API LAYER
# -----------------------
def fetch_weather(city: str):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)

    print("STATUS:", response.status_code)
    print("URL:", response.url)

    if response.status_code != 200:
        print("API Error:", response.text)
        return None

    return response.json()


# -----------------------
# STORAGE LAYER
# -----------------------
def save_data(data):
    with open(FILE_PATH, "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    with open(FILE_PATH, "r") as file:
        return json.load(file)


# -----------------------
# PROCESSING LAYER
# -----------------------
def extract_weather(data):
    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"]
    }


def analyze(weather):
    temp = weather["temperature"]
    wind = weather["wind_speed"]

    if temp > 30:
        temp_status = "Hot"
    elif temp < 15:
        temp_status = "Cold"
    else:
        temp_status = "Moderate"

    wind_status = "Windy" if wind > 8 else "Calm"

    return f"{temp_status} weather with {wind_status} conditions"


# -----------------------
# PRESENTATION LAYER
# -----------------------
def display(weather, analysis):
    print("\n--- Weather Report ---")
    print(f"City: {weather['city']}")
    print(f"Temperature: {weather['temperature']}°C")
    print(f"Condition: {weather['condition']}")
    print(f"Humidity: {weather['humidity']}%")
    print(f"Wind Speed: {weather['wind_speed']} m/s")
    print(f"Analysis: {analysis}")


# -----------------------
# MAIN PIPELINE
# -----------------------
def main():
    city = input("Enter city: ")

    data = fetch_weather(city)
    if not data:
        return

    save_data(data)

    loaded = load_data()
    weather = extract_weather(loaded)

    analysis = analyze(weather)

    display(weather, analysis)
    
    
if __name__ == "__main__":
    main()