
from django.contrib import admin
from .models import Weather

@admin.register(Weather)
class WeatherAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "city",
        "temperature",
        "humidity",
        "description",
        "updated_at",
    )
