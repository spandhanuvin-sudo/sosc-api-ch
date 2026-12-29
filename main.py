import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=12.9141&longitude=74.8560&current=temperature_2m,wind_speed_10m"

print("Getting weather data...")
res = requests.get(url)

if res.status_code == 200:
    data = res.json()
    temp = data["current"]["temperature_2m"]
    wind = data["current"]["wind_speed_10m"]
    time = data["current"]["time"]

    print("Mangaluru Weather:")
    print("Temperature:", temp, "C")
    print("Wind speed:", wind, "km/h")
    print("Time:", time)
else:
    print("Something went wrong. Status code:", res.status_code)
    
