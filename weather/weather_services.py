import requests
import os
from dotenv import load_dotenv
from pathlib import Path
from .models import Weather   # ✅ IMPORT MODEL

# ===============================
# LOAD ENV
# ===============================
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("WEATHER_API_KEY")


# ===============================
# GET WEATHER FUNCTION
# ===============================
def get_weather(city):

    if not API_KEY:
        return {"error": "API key not found in .env file"}

    url = "http://api.weatherapi.com/v1/current.json"

    params = {
        "key": API_KEY,
        "q": city
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        print("RAW RESPONSE:", data)

        # ===============================
        # ERROR HANDLING
        # ===============================
        if "error" in data:
            return {"error": data["error"]["message"]}

        # ===============================
        # PARSE DATA
        # ===============================
        location = data.get("location", {})
        current = data.get("current", {})
        condition = current.get("condition", {})

        weather_data = {
            "city": location.get("name", city),
            "temperature": current.get("temp_c"),
            "humidity": current.get("humidity"),
            "description": condition.get("text")
        }

        # ===============================
        # SAVE TO DATABASE
        # ===============================
        Weather.objects.create(**weather_data)

        return weather_data

    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}