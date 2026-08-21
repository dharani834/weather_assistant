from apscheduler.schedulers.background import BackgroundScheduler
import requests
import os
from dotenv import load_dotenv
from pathlib import Path

# ===============================
# ENV SETUP
# ===============================
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("WEATHER_API_KEY")

# ===============================
# GLOBAL STATE (IMPORTANT)
# ===============================
current_city = "Hyderabad"

latest_weather = {
    "city": "Loading...",
    "temperature": 0,
    "humidity": 0,
    "description": "Loading..."
}

# ===============================
# FETCH WEATHER FUNCTION
# ===============================
def fetch_weather():
    import weather.scheduler as scheduler
    import weather.weather_services as ws

    data = ws.get_weather(scheduler.current_city)

    if "error" not in data:
        scheduler.latest_weather = data



# ===============================
# START CRON JOB
# ===============================
def start():
    scheduler = BackgroundScheduler()

    # run immediately once
    fetch_weather()

    # run every 1 minute
    scheduler.add_job(fetch_weather, 'interval', minutes=1)

    scheduler.start()

    print("⏰ Weather Cron Job Started...")