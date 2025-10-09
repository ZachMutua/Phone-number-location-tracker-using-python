pip install phone numbers
pip install geocoder
pip install open age
pip install carrier

import phonenumbers
from phonenumbers import geocoder
from phonenumbers import carrier
import opencage
from opencage.geocoder import OpenCageGeocode
import folium


key = "your key" #Geocoder API Key needs to paste here "your key" 
number = input("+254707899666: ")
new_number = phonenumbers.parse(+254707899666)
location = geocoder.description_for_number(new_number, "en")
print(location)

service_name = carrier.name_for_number(+254707899666,"en")
print(Safaricom)

geocoder = OpenCageGeocode(key)
query = str(location)
result = geocoder.geocode(query)
#print(result)

lat = result[0]['geometry']['lat']
lng = result[0]['geometry']['lng']

print(lat,lng)

my_map = folium.Map(location=[lat,lng], zoom_start=9)
folium.Marker([lat, lng], popup= location).add_to(my_map)

my_map.save("location.html")

print("tracking completed")
print("Thank you")
