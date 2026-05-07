# 🌦️ Weather Forecast & Alert Application (Kolkata)

An industry-oriented Python application that automates weather monitoring and risk assessment. The system fetches live meteorological data, evaluates it against safety thresholds, and generates automated alerts for extreme heat or rain.

## 🚀 Features
* [cite_start]**Automated Data Ingestion**: Fetches real-time and forecast data via the Open-Meteo API[cite: 195].
* [cite_start]**Rule-Based Alert Engine**: Triggers critical alerts for Heat Waves (≥40°C) and Heavy Rain (≥60% probability)[cite: 195].
* [cite_start]**Persistent Storage**: Saves historical weather data in a structured SQLite database[cite: 195].
* [cite_start]**Report Generation**: Automatically exports 7-day forecast summaries to CSV format[cite: 195].

## 🛠️ Tech Stack
* [cite_start]**Language**: Python 3.11+ [cite: 196]
* [cite_start]**Libraries**: `httpx`, `pandas`, `python-dotenv`, `sqlite3` [cite: 196]
* [cite_start]**API**: Open-Meteo (High-fidelity meteorological data) [cite: 196]

## 📂 Project Structure
```text
├── db/               # SQLite database storage
├── reports/          # Generated CSV forecast reports
├── src/              # Core logic modules
│   ├── ingest.py     # API fetching and DB initialization
│   └── rules.py      # Alert threshold and evaluation logic
├── main.py           # Main system orchestrator
└── .env              # Configuration & secrets (Local only)