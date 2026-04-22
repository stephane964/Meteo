class Weather:
    def __init__(self, city, temp, humidity, wind, description):
        self.city = city
        self._temp = temp
        self._humidity = humidity
        self._wind = wind
        self._description = description

    # Encapsulation (Bloc 3)
    def get_temp(self):
        return self._temp

    def display(self):
        print(f"\n🌍 {self.city}")
        print(f"🌡 Temp: {self._temp}°C")
        print(f"💧 Humidité: {self._humidity}%")
        print(f"💨 Vent: {self._wind} m/s")
        print(f"☁️ Temps: {self._description}")