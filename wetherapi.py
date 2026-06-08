from distro import info
import requests
import sys

def main1():
    
    print("welcome to Weather.arx")
    city_name = input("Enter the name of your city ")
    coords = getweatherapi(city_name)
    if coords is None:
        return
    latitude , longitude = coords 
    temperature , windspeed = getweather(latitude, longitude)
    return temperature , windspeed


        
        
        
        
def getweatherapi(city):
    try:
        response = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1")
        response.raise_for_status()
        data = response.json()
        if "results" in data:
            first = data["results"][0]
            print(f"\nMatch found: {first['name']}, {first.get('country', '')}")
            print(f"Latitude: {first['latitude']}")
            print(f"Longitude: {first['longitude']}")
            return first['latitude'] ,first['longitude']
        else:
            print("\nNo results found for that city.")
    except:
        requests.HTTPError
        print("something went wrong<>")        
        return
    
def getweather(latitude, longitude):
    weather = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    info = weather.json()
    current = info["current"]
    print("\n current weather")
    print("temperature:", current['temperature_2m'])
    print("Wind Speed:", current["wind_speed_10m"])
    return current['temperature_2m'] , current["wind_speed_10m"]

if __name__ == "__main__":
    main1()