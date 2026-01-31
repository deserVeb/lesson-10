import requests

class WeatherParser:
    def __init__(self, city):
        self.city = city

    def get_temperature(self):
        url = f"https://wttr.in/{self.city}?format=j1"
        data = requests.get(url).json()

        temp = data["current_condition"][0]["temp_C"]
        print(f"[Парсер] Температура у {self.city}: {temp}°C")
        return float(temp)
