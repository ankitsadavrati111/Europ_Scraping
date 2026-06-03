import requests
import pandas as pd
import time

# Replace with your valid Google Places API Key
API_KEY = "AIzaSyDJhAr7BZDAGfEpo14vCkvwpaXyQVMZwbQ"

CITIES = {
    "Hässleholm": {"latitude": 56.1667, "longitude": 13.7667},
    "Norrtälje": {"latitude": 59.7667, "longitude": 18.7},
    "Oskarshamn": {"latitude": 57.265, "longitude": 16.45},
    "Höganäs": {"latitude": 56.2, "longitude": 12.5667},
    "Tullinge": {"latitude": 59.2, "longitude": 17.9},
    "Mölnlycke": {"latitude": 57.6667, "longitude": 12.1167},
    "Arvika": {"latitude": 59.6542, "longitude": 12.5914},
    "Lomma": {"latitude": 55.6667, "longitude": 13.0833},
    "Nynäshamn": {"latitude": 58.9, "longitude": 17.95},
    "Bålsta": {"latitude": 59.5833, "longitude": 17.5},
    "Söderhamn": {"latitude": 61.3, "longitude": 17.0833},
    "Ekerö": {"latitude": 59.2833, "longitude": 17.8},
    "Älmhult": {"latitude": 56.55, "longitude": 14.1333},
    "Höllviken": {"latitude": 55.4167, "longitude": 12.95},
    "Jordbro": {"latitude": 59.15, "longitude": 18.1333},
    "Billdal": {"latitude": 57.5833, "longitude": 11.9333},
    "Älta": {"latitude": 59.25, "longitude": 18.1833},
    "Stenungsund": {"latitude": 58.0833, "longitude": 11.8167},
    "Bjärred": {"latitude": 55.7167, "longitude": 13.0167},
    "Saltsjöbaden": {"latitude": 59.2861, "longitude": 18.2872},
    "Åstorp": {"latitude": 56.1347, "longitude": 12.9472},
    "Brevik": {"latitude": 59.35, "longitude": 18.2},
    "Sölvesborg": {"latitude": 56.0442, "longitude": 14.5753},
    "Lysekil": {"latitude": 58.2775, "longitude": 11.4425},
    "Torshälla": {"latitude": 59.4167, "longitude": 16.4667},
    "Fisksätra": {"latitude": 59.2917, "longitude": 18.2528},
    "Kållered": {"latitude": 57.6, "longitude": 12.05},
    "Vendelsö": {"latitude": 59.1805, "longitude": 18.1804},
    "Skanör med Falsterbo": {"latitude": 55.4, "longitude": 12.85},
    "Vega": {"latitude": 59.1903, "longitude": 18.1275},
    "Vaxholm": {"latitude": 59.4031, "longitude": 18.3264},
    "Surte": {"latitude": 57.8167, "longitude": 12.0167},
    "Åkarp": {"latitude": 55.65, "longitude": 13.1167},
    "Hönö": {"latitude": 57.7667, "longitude": 11.7},
    "Lindö": {"latitude": 58.6167, "longitude": 16.25},
    "Sjöberg": {"latitude": 59.4333, "longitude": 18},
    "Viken": {"latitude": 56.15, "longitude": 12.5667},
    "Oskarström": {"latitude": 56.8016, "longitude": 12.9763},
    "Hjuvik": {"latitude": 57.7, "longitude": 11.7167},
    "Kummelnäs": {"latitude": 59.35, "longitude": 18.2833},
    "Karlsborg": {"latitude": 58.5333, "longitude": 14.5167},
    "Öjersjö": {"latitude": 57.7, "longitude": 12.1167},
    "Öckerö": {"latitude": 57.7, "longitude": 11.65},
    "Hällbybrunn": {"latitude": 59.3922, "longitude": 16.4203},
    "Särö": {"latitude": 57.5, "longitude": 11.9333},
    "Borgholm": {"latitude": 56.8792, "longitude": 16.6558},
    "Skogstorp": {"latitude": 59.3333, "longitude": 16.4667},
    "Falkenberg": {"latitude": 56.9053, "longitude": 12.4911},
    "Sundbyberg": {"latitude": 59.3607, "longitude": 17.9717},
    "Solna": {"latitude": 59.3667, "longitude": 18.0167},
    "Lund": {"latitude": 55.7, "longitude": 13.1833},
    "Jakobsberg": {"latitude": 59.4167, "longitude": 17.8333},
    "Nacka": {"latitude": 59.31, "longitude": 18.1639},
    "Djursholm": {"latitude": 59.4, "longitude": 18.0833},
    "Huddinge": {"latitude": 59.2333, "longitude": 17.9833},
    "Tyresö": {"latitude": 59.2333, "longitude": 18.3},
    "Partille": {"latitude": 57.7333, "longitude": 12.1167},
    "Rönninge": {"latitude": 59.2, "longitude": 17.7333}
}

URL = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"
DETAILS_URL = "https://maps.googleapis.com/maps/api/place/details/json"
RADIUS = 50000  # 50 km radius


def get_places(lat, lng, city):
    places = []

    keywords = "mobile phone repair | iphone repair | screen repair | cell phone repair | mobile phone repairs | Samsung repair | iphone screen repair | Macbook Repair Parts | Macbook Parts"

    params = {
        "location": f"{lat},{lng}",
        "radius": RADIUS,
        "keyword": keywords,
        "key": API_KEY
    }

    while True:
        try:
            response = requests.get(URL, params=params)
            data = response.json()

            if "error_message" in data:
                print(f"Error fetching places for {city}: {data['error_message']}")
                return []

            for place in data.get("results", []):
                place_id = place.get("place_id")
                details = get_place_details(place_id)

                places.append({
                    "City": city,
                    "Name": place.get("name"),
                    "Address": details.get("address"),
                    "ZIP Code": details.get("zip_code"),
                    "Phone": details.get("phone"),
                    "Place ID": place_id,
                    "User Rating": place.get("rating"),
                    "Website": details.get("website"),
                })

            next_page_token = data.get("next_page_token")
            if next_page_token:
                print(f"Fetching more results for {city}...")
                time.sleep(5)  # Allow time for token activation
                params["pagetoken"] = next_page_token
            else:
                break
        except Exception as e:
            print(f"Error occurred while fetching places for {city}: {e}")
            break

    return places


def get_place_details(place_id):
    """Fetch detailed business info, including ZIP code, phone number, and website."""
    params = {
        "place_id": place_id,
        "fields": "formatted_address,international_phone_number,website",
        "key": API_KEY
    }

    try:
        response = requests.get(DETAILS_URL, params=params)
        data = response.json()

        if "error_message" in data:
            print(f"Error fetching details for Place ID {place_id}: {data['error_message']}")
            return {"address": "", "zip_code": "", "website": "Not available", "phone": "Not available"}

        result = data.get("result", {})

        address = result.get("formatted_address", "")
        zip_code = extract_zip_code(address)

        return {
            "address": address,
            "zip_code": zip_code,
            "website": result.get("website", "Not available"),
            "phone": result.get("international_phone_number", "Not available"),
        }
    except Exception as e:
        print(f"Error occurred while fetching details for Place ID {place_id}: {e}")
        return {"address": "", "zip_code": "", "website": "Not available", "phone": "Not available"}


def extract_zip_code(address):
    """Extract ZIP code from formatted address using regex."""
    import re
    match = re.search(r"\b\d{4,5}\b", address)  # Matches 4 or 5 digit ZIP codes
    return match.group(0) if match else "Not available"


# Fetch data for all cities
all_places = []
for city, coords in CITIES.items():
    lat, lng = coords["latitude"], coords["longitude"]
    print(f"Fetching data for {city}...")

    city_data = get_places(lat, lng, city)
    all_places.extend(city_data)

    # Save progress after each city (prevents data loss if script stops)
    df = pd.DataFrame(all_places)
    df.to_csv("EU_Sweden_Mobile_Repair_Shops2.csv", index=False)

print("Data saved to EU_Sweden_Mobile_Repair_Shops2.csv")
