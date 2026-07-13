from dotenv import load_dotenv
import os
import requests

load_dotenv()

API_KEY = os.getenv("API_KEY")
CITY = input("Enter City Name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

if response.status_code == 200:
    humidity = data["main"]["humidity"]
    temp = data["main"]["temp"]
    weather = data["weather"][0]["description"]
    wind = data["wind"]["speed"]

    print(f"🏙️City: {CITY}")
    print(f"🌞Temperature: {temp}°C")
    print(f"☁️Weather: {weather}")
    print(f"🌧️Humidity: {humidity}%")
    print(f"Wind Speed: {wind} m/s")
else:
    print("Error:", data)
