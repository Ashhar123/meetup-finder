import os
import requests
from dotenv import load_dotenv
from geopy.distance import geodesic
from geopy.geocoders import Nominatim

load_dotenv()
API_KEY = os.getenv("API")

def geocode_place(query):
    url = "https://places.googleapis.com/v1/places:searchText"
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY,
        "X-Goog-FieldMask": "places.location,places.displayName,places.formattedAddress"
    }
    body = {
        "textQuery": query,
        "maxResultCount": 1
    }

    response = requests.post(url, headers=headers, json=body)
    if response.status_code != 200:
        print("Geocoding API error:", response.json())
        return None

    results = response.json().get("places", [])
    if not results:
        return None

    place = results[0]
    lat = place["location"]["latitude"]
    lon = place["location"]["longitude"]
    label = place["displayName"]["text"]
    return (lat, lon), label

geolocator = Nominatim(user_agent="meetup_finder")

friends = []
count = int(input("How many friends are meeting? "))

for i in range(count):
    place = input(f"Friend {i + 1} location: ")
    result = geocode_place(place)
    if result is None:
        print(f"Location not found for Friend {i + 1}, skipping.")
        continue
    coords, label = result
    friends.append(coords)
    print(f"Found Friend {i + 1}: {label} {coords}")

if not friends:
    print("No valid locations found.")
    exit()

mid_lat = sum(f[0] for f in friends) / len(friends)
mid_lon = sum(f[1] for f in friends) / len(friends)

round_lat = round(mid_lat, 4)
round_lon = round(mid_lon, 4)
midpoint = (round_lat, round_lon)

print("\nMidpoint is:", midpoint)
maps_url = f"https://www.google.com/maps?q={round_lat},{round_lon}"
print("Open meeting spot:", maps_url)

for i, friend in enumerate(friends):
    dist = geodesic(friend, midpoint).km
    print(f"Friend {i + 1} travels (km):", round(dist, 2))


url = "https://places.googleapis.com/v1/places:searchNearby"
headers = {
    "Content-Type": "application/json",
    "X-Goog-Api-Key": API_KEY,
    "X-Goog-FieldMask": "places.displayName,places.primaryTypeDisplayName,places.formattedAddress,places.googleMapsUri"
}

places = []
for radius in [1000.0, 2500.0, 5000.0]:
    body = {
        "includedTypes": [
            "cafe", "coffee_shop", "park",
            "library", "cultural_landmark", "shopping_mall"
        ],
        "maxResultCount": 5,
        "locationRestriction": {
            "circle": {
                "center": {"latitude": round_lat, "longitude": round_lon},
                "radius": radius
            }
        }
    }

    response = requests.post(url, headers=headers, json=body)
    data = response.json()

    if response.status_code != 200:
        print("API error:", data)
        break

    places = data.get("places", [])
    if places:
        print(f"\nNearby public spots (within {int(radius)}m):")
        break

if not places:
    print("No public spots found even within 5 km.")
else:
    for place in places:
        name = place["displayName"]["text"]
        kind = place.get("primaryTypeDisplayName", {}).get("text", "Spot")
        link = place["googleMapsUri"]
        print(f"- {name} ({kind}): {link}")

