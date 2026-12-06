## Automation
The data refreshes automatically via GitHub Actions (`.github/workflows/update-weather.yml`), which runs `fetch_weather.py` every hour and commits the updated CSV back to the repo. The `last_updated_utc` column in the CSV confirms data freshness.

## Data Pipeline
Python (Open-Meteo API) → GitHub CSV → Google Sheets (`IMPORTDATA`) → Looker Studio dashboard. Refreshes hourly without manual intervention.