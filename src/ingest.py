import httpx
import sqlite3
import json
import datetime as dt

# Open-Meteo URL formatted for Kolkata's coordinates [cite: 300-306]
API_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude={lat}&longitude={lon}"
    "&hourly=temperature_2m,relative_humidity_2m,precipitation_probability,wind_speed_10m"
    "&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max"
    "&timezone={tz}"
)

def fetch_weather(lat, lon, tz):
    """Fetches real-time weather data [cite: 307-310]."""
    url = API_URL.format(lat=lat, lon=lon, tz=tz)
    with httpx.Client(timeout=20) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.json()

def init_db(db_path):
    """Initializes the SQLite schema [cite: 265-292]."""
    conn = sqlite3.connect(db_path)
    conn.execute("""CREATE TABLE IF NOT EXISTS weather_hourly (
        ts TEXT PRIMARY KEY, temp REAL, humidity REAL, rain_prob REAL, wind REAL)""")
    conn.execute("""CREATE TABLE IF NOT EXISTS weather_daily (
        date TEXT PRIMARY KEY, tmax REAL, tmin REAL, rain_mm REAL, rain_prob REAL)""")
    conn.commit()
    conn.close()