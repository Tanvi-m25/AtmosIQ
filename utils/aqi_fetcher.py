import requests
import pandas as pd

# Replace with your WAQI token
WAQI_TOKEN = "d0f5a5fd1e2b68ae4db8aa8ed7a60f46142fa1a8"

# Major Indian cities
INDIAN_CITIES = [
    "Delhi", "Mumbai", "Bangalore", "Kolkata", "Chennai",
    "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow",
    "Kanpur", "Nagpur", "Indore", "Patna", "Bhopal",
    "Ludhiana", "Agra", "Nashik", "Vadodara", "Rajkot",
    "Varanasi", "Srinagar", "Amritsar", "Chandigarh", "Guwahati",
    "Shimla", "Dehradun", "Ranchi", "Raipur", "Bhubaneswar"
]

def get_aqi_data(city: str):
    """Fetch real-time AQI for a specific city"""
    try:
        url = f"https://api.waqi.info/feed/{city}/?token={WAQI_TOKEN}"
        response = requests.get(url, timeout=10)
        data = response.json()
        
        if data.get("status") == "ok":
            aqi_data = data["data"]
            return {
                "city": city,
                "aqi": aqi_data.get("aqi", "N/A"),
                "pm25": aqi_data.get("iaqi", {}).get("pm25", {}).get("v", "N/A"),
                "pm10": aqi_data.get("iaqi", {}).get("pm10", {}).get("v", "N/A"),
                "temp": aqi_data.get("iaqi", {}).get("t", {}).get("v", "N/A"),
                "humidity": aqi_data.get("iaqi", {}).get("h", {}).get("v", "N/A"),
                "time": aqi_data.get("time", {}).get("s", "N/A"),
                "forecast": aqi_data.get("forecast", {})
            }
    except Exception as e:
        print(f"Error fetching {city}: {e}")
    
    return None

def get_all_cities_aqi():
    """Fetch AQI for all major Indian cities"""
    results = []
    for city in INDIAN_CITIES:
        data = get_aqi_data(city)
        if data:
            results.append(data)
    return pd.DataFrame(results)

def search_city(query: str):
    """Search for cities matching query"""
    query = query.lower()
    matches = [city for city in INDIAN_CITIES if query in city.lower()]
    return matches