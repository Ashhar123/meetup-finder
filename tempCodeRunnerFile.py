from geopy.distance import geodesic
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="meetup_finder")

place_a = input("Friend A location: ")
loc_a = geolocator.geocode(place_a)
if loc_a is None:
    print("Location of A Not Found")
    exit()
friend_a = (loc_a.latitude, loc_a.longitude)
place_b = input("Friend B location: ")
loc_b = geolocator.geocode(place_b)
if loc_b is None:
    print("Location of B Not Found")
    exit()
friend_b = (loc_b.latitude, loc_b.longitude)
print("Found Friend A:", friend_a)
print("Found Friend B:", friend_b)
mid_lat = (friend_a[0] + friend_b[0]) / 2
mid_lon = (friend_a[1] + friend_b[1]) / 2

round_lat = round(mid_lat, 4)
round_lon = round(mid_lon, 4)

midpoint = (round_lat, round_lon)
print("Midpoint is:", midpoint)
dist_a = geodesic(friend_a, midpoint).km
dist_b = geodesic(friend_b, midpoint).km
maps_url = f"https://www.google.com/maps?q={round_lat},{round_lon}"
print("Open meeting spot:", maps_url)
print("Friend A travels (km):", round(dist_a, 2))
print("Friend B travels (km):", round(dist_b, 2))