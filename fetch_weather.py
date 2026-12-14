import requests
import pandas as pd
from datetime import datetime, timezone
import time

# List of cities with lat/lon (you can expand this)
cities = [
    {"city": "Lagos", "country": "Nigeria", "lat": 6.5244, "lon": 3.3792},
    {"city": "Abuja", "country": "Nigeria", "lat": 9.0765, "lon": 7.3986},
    {"city": "Nairobi", "country": "Kenya", "lat": -1.2921, "lon": 36.8219},
    {"city": "Accra", "country": "Ghana", "lat": 5.6037, "lon": -0.1870},
    {"city": "Cairo", "country": "Egypt", "lat": 30.0444, "lon": 31.2357},
    {"city": "Cape Town", "country": "South Africa",
        "lat": -33.9249, "lon": 18.4241},
    {"city": "Johannesburg", "country": "South Africa",
        "lat": -26.2041, "lon": 28.0473},
    {"city": "Casablanca", "country": "Morocco", "lat": 33.5731, "lon": -7.5898},
    {"city": "Addis Ababa", "country": "Ethiopia", "lat": 9.0320, "lon": 38.7469},
    {"city": "Dakar", "country": "Senegal", "lat": 14.7167, "lon": -17.4677},
    {"city": "Kampala", "country": "Uganda", "lat": 0.3476, "lon": 32.5825},
    {"city": "Kigali", "country": "Rwanda", "lat": -1.9441, "lon": 30.0619},
    {"city": "Dar es Salaam", "country": "Tanzania", "lat": -6.7924, "lon": 39.2083},
    {"city": "Luanda", "country": "Angola", "lat": -8.8390, "lon": 13.2894},
    {"city": "Khartoum", "country": "Sudan", "lat": 15.5007, "lon": 32.5599},
]

rows = []
for c in cities:
    url = f"https://api.open-meteo.com/v1/forecast?latitude={c['lat']}&longitude={c['lon']}&current_weather=true"

    # Retry up to 3 times with a 10-second timeout
    for attempt in range(3):
        try:
            r = requests.get(url, timeout=10)
            r.raise_for_status()
            current = r.json().get("current_weather", {})
            rows.append({
                "city": c["city"],
                "country": c["country"],
                "latitude": c["lat"],
                "longitude": c["lon"],
                "temperature_c": current.get("temperature"),
                "windspeed_kmh": current.get("windspeed"),
                "weathercode": current.get("weathercode"),
                "date": current.get("time", "")[:10] if current.get("time") else None,
                "time": current.get("time", "")[11:16] if current.get("time") else None,
            })
            break  # Success, move to next city
        except requests.exceptions.RequestException as e:
            print(f"Attempt {attempt + 1} failed for {c['city']}: {e}")
            time.sleep(5)  # Wait 5 seconds before retrying
    else:
        print(
            f"Failed to fetch data for {c['city']} after 3 attempts. Skipping.")

df = pd.DataFrame(rows)

df['last_updated_utc'] = datetime.now(
    timezone.utc).strftime('%Y-%m-%d %H:%M:%S')

df.to_csv("weather_data.csv", index=False)

print(f"Fetched weather for {len(df)} cities")
print(df.head())
