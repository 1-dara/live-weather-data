# Live Weather Dashboard: African Cities

**Tools:** Python (requests, pandas), GitHub Actions, Google Sheets, Looker Studio
**Data Source:** Open-Meteo API (free, no key required)

## What This Project Demonstrates
This is a fully automated, browser-only data pipeline that updates itself hourly. It proves I can:
- Fetch live data from a public API using Python
- Automate that fetch with GitHub Actions (no server required)
- Bridge GitHub to Google Sheets using `IMPORTDATA`
- Build a live, shareable dashboard in Looker Studio with geospatial visualization

## The Data Pipeline
1. **`fetch_weather.py`** calls the Open-Meteo API for 15 African cities and saves current conditions to `weather_data.csv`.
2. **GitHub Actions** runs the script every hour and commits the updated CSV back to the repo.
3. **Google Sheets** pulls the CSV using `IMPORTDATA`.
4. **Looker Studio** connects to the Google Sheet and displays the live dashboard.

## Automation
The data refreshes automatically via GitHub Actions (`.github/workflows/update-weather.yml`), which runs `fetch_weather.py` every hour and commits the updated CSV back to the repo. The `last_updated_utc` column in the CSV confirms data freshness at a glance.

## Live Dashboard
[View the Live Weather Dashboard](https://datastudio.google.com/reporting/fbbc4b9a-24f1-45a7-a731-cb0c1b1a9e16)

## What the Dashboard Shows
- **Google Map:** 15 African cities with hover tooltips showing temperature and wind speed.
- **KPI Scorecard:** Average temperature across all cities.
- **Temperature Bar Chart:** Ranked by city, showing which cities are hottest.
- **Wind Speed Bar Chart:** Ranked by city, showing windier locations.
- **Data Freshness Scorecard:** The `last_updated_utc` timestamp, proving the pipeline is live.

## Cities Covered
Lagos, Abuja, Nairobi, Accra, Cairo, Cape Town, Johannesburg, Casablanca, Addis Ababa, Dakar, Kampala, Kigali, Dar es Salaam, Luanda, Khartoum.

## How to Replicate
1. Run `fetch_weather.py` locally.
2. Push `weather_data.csv` to a public GitHub repo.
3. Add `.github/workflows/update-weather.yml` to automate hourly refreshes.
4. Create a Google Sheet with the `IMPORTDATA` formula.
5. Connect Looker Studio to the Google Sheet.
6. Publish with "Anyone with the link" and "Owner's credentials".

## Limitations
Looker Studio's refresh rate is limited by Google Sheets (~hourly), not real-time. Tableau Public cannot read a live URL, which is why Looker Studio was used for this project.