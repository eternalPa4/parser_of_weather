import requests

def get_weather(city):

    try:
        url = "https://geocoding-api.open-meteo.com/v1/search"
        resp = requests.get(url, params={"name": city, "count": 1, "language": "ru"}, timeout=5)
        data = resp.json()

        if not data.get("results"):
            print(f"Город  '{city}'  не найден!")
            return
        
        result = data["results"][0]
        lat, lon = result["latitude"], result["longitude"]
        print(f"Город: {result['name']}, {result.get('country', '')}")

        weather_url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": lat,
            "longitude": lon,
            "current": ["temperature_2m", "relative_humidity_2m", "wind_speed_10m", "weathercode"],
            "timezone": "auto"
        }

        weather_resp = requests.get(weather_url, params=params)

        weather = weather_resp.json()["current"]

        print(f"Температура: {weather['temperature_2m']}°C")
        print(f"Влажность: {weather['relative_humidity_2m']}%")
        print(f"Ветер: {weather['wind_speed_10m']} км/ч")
    except requests.exceptions.ConnectionError:
        print(f"Ошибка: нет подключения к интернету.")
    except requests.exceptions.Timeout:
        print(f"Ошибка: сервер не отвечает.")
    except requests.exceptions.HTTPError:
        print(f"Ошибка HTTP.")



def main():
    while(True):
        des = input(f"Вы хотите продолжить?")
        if des.strip().lower() in ("да", "y", "yes"):
            city = input(f"Введите название города: ")
            get_weather(city)
        else:
            print(f"Работа завершена!")
            break




if __name__ == "__main__":
    main()
