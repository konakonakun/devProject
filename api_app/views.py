import requests
from django.shortcuts import render


def home(request):
    context = {}

    # ① 天気情報API（Open-Meteo）
    locations = {
        "Kanazawa": {"lat": 36.59, "lon": 136.60},
        "Tokyo": {"lat": 35.68, "lon": 139.76},
        "Osaka": {"lat": 34.69, "lon": 135.50},
        "Sapporo": {"lat": 43.06, "lon": 141.35},
        "Naha": {"lat": 26.21, "lon": 127.68},
    }

    if "weather" in request.GET:
        city = request.GET.get("city", "Kanazawa")

        if city in locations:
            lat = locations[city]["lat"]
            lon = locations[city]["lon"]

            url = (
                f"https://api.open-meteo.com/v1/forecast"
                f"?latitude={lat}&longitude={lon}"
                f"&current=temperature_2m,wind_speed_10m"
            )

            try:
                response = requests.get(url, timeout=10)
                response.raise_for_status()
                data = response.json()

                context["weather"] = {
                    "city": city,
                    "temperature": data["current"]["temperature_2m"],
                    "windspeed": data["current"]["wind_speed_10m"],
                }
            except requests.RequestException:
                context["weather_error"] = "天気情報を取得できませんでした。"

    # ② ポケモンAPI（PokeAPI）
    if "pokemon_search" in request.GET:
        name = request.GET.get("pokemon", "").strip().lower()

        if name:
            try:
                response = requests.get(
                    f"https://pokeapi.co/api/v2/pokemon/{name}",
                    timeout=10
                )
                response.raise_for_status()
                data = response.json()

                context["pokemon"] = {
                    "name": data["name"],
                    "image": data["sprites"]["front_default"],
                    "types": [t["type"]["name"] for t in data["types"]],
                }
            except requests.RequestException:
                context["pokemon_error"] = "ポケモンが見つかりませんでした。"

    # ③ 犬の画像API（Dog API）
    if "dog_search" in request.GET:
        try:
            response = requests.get(
                "https://dog.ceo/api/breeds/image/random",
                timeout=10
            )
            response.raise_for_status()
            data = response.json()

            context["dog"] = {
                "image": data["message"]
            }
        except (requests.RequestException, KeyError):
            context["dog_error"] = "犬の画像を取得できませんでした。"

    return render(request, "api_app/index.html", context)