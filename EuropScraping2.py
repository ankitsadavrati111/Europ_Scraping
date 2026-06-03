import requests
import pandas as pd
import time

# Replace with your valid Google Places API Key
API_KEY = "AIzaSyDJhAr7BZDAGfEpo14vCkvwpaXyQVMZwbQ"

CITIES = {
    "Bigastro": {"latitude": 38.0631, "longitude": -0.8956},
    "Canet de Berenguer": {"latitude": 39.6794, "longitude": -0.2206},
    "Lekeitio": {"latitude": 43.3622, "longitude": -2.4961},
    "Castellar y Oliveral": {"latitude": 39.4264, "longitude": -0.3642},
    "Villanueva del Ariscal": {"latitude": 37.3833, "longitude": -6.1333},
    "Teyá": {"latitude": 41.499, "longitude": 2.324},
    "Roda del Ter": {"latitude": 41.9839, "longitude": 2.3106},
    "Nazaret": {"latitude": 39.4481, "longitude": -0.3335},
    "Navarcles": {"latitude": 41.752, "longitude": 1.903},
    "Tanos": {"latitude": 43.3325, "longitude": -4.0438},
    "Cájar": {"latitude": 37.1333, "longitude": -3.5667},
    "Capellades": {"latitude": 41.5319, "longitude": 1.6867},
    "Sarriá de Ter": {"latitude": 42.014, "longitude": 2.818},
    "Bellreguart": {"latitude": 38.9464, "longitude": -0.1625},
    "Rafal": {"latitude": 38.1, "longitude": -0.8333},
    "Formentera de Segura": {"latitude": 38.0833, "longitude": -0.75},
    "Hostalrich": {"latitude": 41.75, "longitude": 2.6333},
    "Albuixech": {"latitude": 39.5436, "longitude": -0.3217},
    "Jun": {"latitude": 37.2167, "longitude": -3.6},
    "Sierrapando": {"latitude": 43.3436, "longitude": -4.0367},
    "Bonrepós y Mirambell": {"latitude": 39.5206, "longitude": -0.365},
    "San Hipólito de Voltregá": {"latitude": 42.0172, "longitude": 2.2389},
    "Vinalesa": {"latitude": 39.5381, "longitude": -0.3706},
    "Alfara del Patriarca": {"latitude": 39.5436, "longitude": -0.385},
    "Caldas de Estrach": {"latitude": 41.5719, "longitude": 2.5286},
    "San Andrés": {"latitude": 28.5042, "longitude": -16.1931},
    "Miramar": {"latitude": 38.95, "longitude": -0.1389},
    "Castilleja de Guzmán": {"latitude": 37.4, "longitude": -6.05},
    "Barreda": {"latitude": 43.3722, "longitude": -4.0408},
    "Masalfasar": {"latitude": 39.5611, "longitude": -0.325},
    "Almoines": {"latitude": 38.9433, "longitude": -0.1822},
    "Benisanó": {"latitude": 39.6136, "longitude": -0.5778},
    "Molnás": {"latitude": 41.15, "longitude": 1.3167},
    "Varea": {"latitude": 42.4636, "longitude": -2.4072},
    "El Saler": {"latitude": 39.3825, "longitude": -0.3325},
    "Fuente de San Luis": {"latitude": 39.4442, "longitude": -0.3675},
    "El Perelló": {"latitude": 39.2797, "longitude": -0.2775},
    "Benirredrá": {"latitude": 38.9611, "longitude": -0.1919},
    "Ganzo": {"latitude": 43.3591, "longitude": -4.0673},
    "Benzú": {"latitude": 35.9161, "longitude": -5.3731},
    "Carpesa": {"latitude": 39.5167, "longitude": -0.3778},
    "El Puente del Arzobispo": {"latitude": 39.8, "longitude": -5.1667},
    "Igueldo": {"latitude": 43.3089, "longitude": -2.0372},
    "Palmera": {"latitude": 38.9417, "longitude": -0.1517},
    "Hortaleza": {"latitude": 40.4667, "longitude": -3.6333},
    "Torres": {"latitude": 43.3532, "longitude": -4.0684}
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
    df.to_csv("EU_Spain_Mobile_Repair_Shops9.csv", index=False)

print("Data saved to EU_Spain_Mobile_Repair_Shops9.csv")
