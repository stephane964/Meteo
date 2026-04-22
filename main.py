from api import fetch_weather
from models import Weather
from services import save_weather

def run():
    print("=== 🌦 Explorateur de Données Météo ===")

    while True:
        city = input("\nVille (ou exit) : ")

        if city == "exit":
            break

        data = fetch_weather(city)

        if "main" in data:
            weather = Weather(
                city,
                data["main"]["temp"],
                data["main"]["humidity"],
                data["wind"]["speed"],
                data["weather"][0]["description"]
            )

            weather.display()

            save_weather({
                "city": city,
                "temp": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"]
            })

        else:
            print("❌ Ville introuvable")

if __name__ == "__main__":
    run()