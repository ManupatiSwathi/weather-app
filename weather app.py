import requests

# Replace YOUR_API_KEY with your actual OpenWeatherMap API Key
API_KEY = "YOUR_API_KEY"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"   # to get temperature in Celsius
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        temp = data["main"]["temp"]
        condition = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        print(f"\nWeather in {city.title()}:")
        print(f"Temperature: {temp}°C")
        print(f"Condition: {condition.title()}")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind} m/s\n")

    else:
        print("\nCity not found! Please try again.\n")

def weather_app():
    print("=== Simple Python Weather App ===")

    while True:
        city = input("\nEnter city name (or type 'exit' to quit): ")

        if city.lower() == "exit":
            print("Goodbye!")
            break
        
        get_weather(city)

# Run the app
weather_app()
