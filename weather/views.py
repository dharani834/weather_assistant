from django.shortcuts import render
from django.http import JsonResponse
from .weather_services import get_weather
import weather.scheduler as scheduler


# =========================
# HOME PAGE
# =========================
def home(request):
    return render(request, "home.html")


# =========================
# WEATHER API (FIXED)
# =========================
def weather_api(request):

    city = request.GET.get("city")

    if not city:
        return JsonResponse({"error": "city is required"}, status=400)

    # 🔥 Always update current city for scheduler
    scheduler.current_city = city

    # 🔥 Always fetch fresh data for requested city
    data = get_weather(city)

    # (optional) store last result in memory
    scheduler.latest_weather = data

    return JsonResponse(data)