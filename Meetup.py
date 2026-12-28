import os
import requests
from dotenv import load_dotenv
from geopy.distance import geodesic
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="meetup_finder")

friends = []
count = int(input("How many friends are meeting? "))

for i in range(count):
    place = input(f"Friend {i + 1} location: ")
    loc = geolocator.geocode(place)
    if loc is None:
        print(f"Location not found for Friend {i + 1}, skipping.")
        continue
    friends.append((loc.latitude, loc.longitude))
    print(f"Found Friend {i + 1}:", (loc.latitude, loc.longitude))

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
load_dotenv()
API_KEY = os.getenv("API")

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

print("Key loaded:", bool(API_KEY), "Length:", len(API_KEY or ""))