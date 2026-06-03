import requests
import pandas as pd
import time

# Replace with your valid Google Places API Key
API_KEY = "AIzaSyBV4v3OfAfcu1lkVrIRGvd-AlRb31Lmk_U"

CITIES = {
    "Saedinenie": {"latitude": 42.0167, "longitude": 24.6167},
    "Bobov Dol": {"latitude": 42.3667, "longitude": 23.1667},
    "Tsarevo": {"latitude": 42.0833, "longitude": 27.7667},
    "Kuklen": {"latitude": 42.0167, "longitude": 24.6167},
    "Tvarditsa": {"latitude": 42.5, "longitude": 26.0},
    "Yakoruda": {"latitude": 41.8833, "longitude": 23.6167},
    "Elena": {"latitude": 42.9, "longitude": 25.6},
    "Topolovgrad": {"latitude": 42.0833, "longitude": 26.1667},
    "Bozhurishte": {"latitude": 42.7167, "longitude": 23.0167},
    "Chepelare": {"latitude": 41.6333, "longitude": 24.6833},
    "Oryahovo": {"latitude": 43.5667, "longitude": 24.4167},
    "Sozopol": {"latitude": 42.4167, "longitude": 27.7},
    "Belogradchik": {"latitude": 43.5667, "longitude": 22.7},
    "Perushtitsa": {"latitude": 42.0167, "longitude": 24.6167},
    "Zlatitsa": {"latitude": 42.6, "longitude": 24.25},
    "Strazhitsa": {"latitude": 43.15, "longitude": 25.75},
    "Krumovgrad": {"latitude": 41.55, "longitude": 25.3667},
    "Kameno": {"latitude": 42.4167, "longitude": 27.5},
    "Dalgopol": {"latitude": 43.0167, "longitude": 27.5},
    "Vetovo": {"latitude": 43.5, "longitude": 26.0},
    "Suvorovo": {"latitude": 43.4167, "longitude": 27.5},
    "Dolni Dabnik": {"latitude": 43.6167, "longitude": 24.5},
    "Dolna Banya": {"latitude": 42.0833, "longitude": 23.95},
    "Pravets": {"latitude": 42.8, "longitude": 23.9},
    "Nedelino": {"latitude": 41.5, "longitude": 25.4},
    "Polski Trambesh": {"latitude": 43.5667, "longitude": 25.4167},
    "Trastenik": {"latitude": 42.8, "longitude": 23.7},
    "Bratsigovo": {"latitude": 42.0167, "longitude": 24.5},
    "Koynare": {"latitude": 43.6167, "longitude": 25.4167},
    "Godech": {"latitude": 42.7, "longitude": 23.1167}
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
    df.to_csv("EU_Bulgariya_Mobile_Repair_Shops5.csv", index=False)

print("Data saved to EU_Bulgariya_Mobile_Repair_Shops5.csv")
