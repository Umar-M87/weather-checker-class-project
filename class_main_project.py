# weather checker
import requests
# print(dir(requests))
api_key = "c99e2b907e70b05e0b58c85e587266bc"
# base_url = "https://api.openweathermap.org/data/2.5/weather?q={city name}&appid={API key}"
base_url = "https://api.openweathermap.org/data/2.5/weather"

def fetch_weather(city):
    param = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    resp = requests.get(base_url, params = param)
    # print(resp.url)
    if resp.status_code != 200:
        print("Error getting fetching the weather")
        return None
    
    data = resp.json()
    # print(data), city, temperature, description, humidity,wind speed
    # print(dir(resp))
    # whenever you get a response 200, it means success
    # weather['city'],weather['temperature']
    
    weather = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "description": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
        "humidity": data["main"]["humidity"]
    }

    return weather
    

def run():
    print("weather Checker")
    city = input("Enter the city name: ")
    result = fetch_weather(city)
    # result["city"] = weather["city"]
    # print(result)    
    if result:
        print(f"The weather result of the city {result["city"]}: ")
        print(f"Temperature is: {result["temperature"]}°C")
        print(f"description is: {result["description"]}")
        print(f"wind speed is: {result["wind_speed"]}")
        print(f"Humidity is: {result["humidity"]}")
    else:
        print(f"Sorry we could not fetch the weather of that {city}")
        


run()