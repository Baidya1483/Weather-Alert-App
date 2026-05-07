import os
import pandas as pd
from dotenv import load_dotenv
from src.ingest import fetch_weather, init_db
from src.rules import evaluate_alerts

load_dotenv()

def run_system():
    # Load settings from .env
    city = os.getenv("CITY_NAME")
    lat = os.getenv("LAT")
    lon = os.getenv("LON")
    tz = os.getenv("TIMEZONE")
    db_file = "db/weather.db"

    print(f"🚀 Starting Weather Monitor for {city}...")
    
    if not os.path.exists("db"): os.makedirs("db")
    if not os.path.exists("reports"): os.makedirs("reports")
    init_db(db_file)

    # 1. Ingest [cite: 31]
    data = fetch_weather(lat, lon, tz)
    curr_temp = data['hourly']['temperature_2m'][0]
    curr_prob = data['hourly']['precipitation_probability'][0]
    curr_hum = data['hourly']['relative_humidity_2m'][0]

    # 2. Analyze Alerts [cite: 31]
    alerts = evaluate_alerts(curr_temp, curr_prob, curr_hum)

    # 3. Display Output [cite: 69-72]
    print(f"\n📍 Location: {city}")
    print(f"🌡️ Temperature: {curr_temp}°C")
    print(f"💧 Humidity: {curr_hum}%")
    print(f"🌧️ Rain Chance: {curr_prob}%")
    
    if alerts:
        print("\n⚠️ ACTIVE ALERTS:")
        for a in alerts:
            print(f"- [{a.severity.upper()}] {a.label}")
    else:
        print("\n✅ Conditions are normal.")

    # 4. Save Report [cite: 73, 89]
    df = pd.DataFrame(data['daily'])
    report_path = f"reports/{city}_7day_forecast.csv"
    df.to_csv(report_path, index=False)
    print(f"\n📊 7-Day Forecast saved to: {report_path}")

if __name__ == "__main__":
    run_system()