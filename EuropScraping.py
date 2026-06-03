import requests
import pandas as pd
import time

# Replace with your valid Google Places API Key
API_KEY = "AIzaSyDJhAr7BZDAGfEpo14vCkvwpaXyQVMZwbQ"

CITIES = {

     "Stockholm": {"latitude": 59.3294, "longitude": 18.0686},
    "Gothenburg": {"latitude": 57.7075, "longitude": 11.9675},
    "Malmö": {"latitude": 55.6058, "longitude": 13.0358},
    "Uppsala": {"latitude": 59.8601, "longitude": 17.64},
    "Norrköping": {"latitude": 58.6, "longitude": 16.2},
    "Västerås": {"latitude": 59.6161, "longitude": 16.5528},
    "Örebro": {"latitude": 59.2739, "longitude": 15.2075},
    "Linköping": {"latitude": 58.4158, "longitude": 15.6253},
    "Borås": {"latitude": 57.7211, "longitude": 12.9403},
    "Helsingborg": {"latitude": 56.05, "longitude": 12.7167},
    "Jönköping": {"latitude": 57.7828, "longitude": 14.1606},
    "Sundsvall": {"latitude": 62.4, "longitude": 17.3167},
    "Gävle": {"latitude": 60.6747, "longitude": 17.1417},
    "Umeå": {"latitude": 63.825, "longitude": 20.2639},
    "Södertälje": {"latitude": 59.1958, "longitude": 17.6281},
    "Halmstad": {"latitude": 56.6739, "longitude": 12.8572},
    "Eskilstuna": {"latitude": 59.3708, "longitude": 16.5097},
    "Karlskrona": {"latitude": 56.1608, "longitude": 15.5861},
    "Växjö": {"latitude": 56.8769, "longitude": 14.8092},
    "Karlstad": {"latitude": 59.3783, "longitude": 13.5042},
    "Täby": {"latitude": 59.4333, "longitude": 18.0833},
    "Trollhättan": {"latitude": 58.2828, "longitude": 12.2892},
    "Östersund": {"latitude": 63.1792, "longitude": 14.6358},
    "Luleå": {"latitude": 65.5844, "longitude": 22.1539},
    "Upplands Väsby": {"latitude": 59.5167, "longitude": 17.9167},
    "Trelleborg": {"latitude": 55.3667, "longitude": 13.1667},
    "Ängelholm": {"latitude": 56.25, "longitude": 12.85},
    "Kalmar": {"latitude": 56.6614, "longitude": 16.3628},
    "Lidköping": {"latitude": 58.5, "longitude": 13.1833},
    "Skövde": {"latitude": 58.3833, "longitude": 13.85},
    "Nyköping": {"latitude": 58.7531, "longitude": 17.0086},
    "Tumba": {"latitude": 59.2, "longitude": 17.8167},
    "Falun": {"latitude": 60.6072, "longitude": 15.6311},
    "Västervik": {"latitude": 57.75, "longitude": 16.6333},
    "Varberg": {"latitude": 57.1167, "longitude": 12.2167},
    "Uddevalla": {"latitude": 58.3492, "longitude": 11.9381},
    "Landskrona": {"latitude": 55.8706, "longitude": 12.8311},
    "Staffanstorp": {"latitude": 55.6333, "longitude": 13.2},
    "Lidingö": {"latitude": 59.3667, "longitude": 18.15},
    "Ystad": {"latitude": 55.4167, "longitude": 13.8333},
    "Visby": {"latitude": 57.6347, "longitude": 18.2992},
    "Boo": {"latitude": 59.3167, "longitude": 18.25},
    "Kungsbacka": {"latitude": 57.4833, "longitude": 12.0667},
    "Kungälv": {"latitude": 57.8667, "longitude": 11.9667},
    "Huskvarna": {"latitude": 57.8, "longitude": 14.2667},
    "Enköping": {"latitude": 59.6356, "longitude": 17.0764},
    "Karlshamn": {"latitude": 56.1667, "longitude": 14.85},
    "Härnösand": {"latitude": 62.6361, "longitude": 17.9411}
}

URL = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"
DETAILS_URL = "https://maps.googleapis.com/maps/api/place/details/json"
RADIUS = 50000  # 50 km radius


def get_places(lat, lng, city):
    places = []

    keywords = "mobile phone repair | cell phone repair | phone screen repair | cracked screen fix | iPhone repair | Samsung repair | iPad repair | Macbook Repair Parts | MacBook repair | tablet repair | charging port repair | battery replacement | water damage repair | smartphone repair"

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
    df.to_csv("EU_Sweden_Mobile_Repair_Shops1.csv", index=False)

print("Data saved to EU_Sweden_Mobile_Repair_Shops1.csv")
