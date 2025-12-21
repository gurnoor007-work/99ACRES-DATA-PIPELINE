import json
import pandas as pd

#Import the data
with open('response_.json', 'r') as f:
    data = json.load(f)

properties = data['properties']

PROPERT_NAME=[]
LOCALITY=[]
CITY=[]
MAX_PRICE=[]
MIN_PRICE=[]
PRICE_PER_UNIT_AREA=[]
LATITUDE=[]
LONGITUDE=[]
MAX_AREA=[]
MIN_AREA=[]

extracted_data = []

for p in properties:
    # Check if 'PROP_NAME' exists; if not, look in 'location' -> 'projectName'
    name = p.get('PROP_NAME')
    if not name:
        name = p.get('location', {}).get('projectName')
        
    # LOCALITY
    locality = p.get('LOCALITY')
    if not locality:
        locality = p.get('location', {}).get('localityName')

    # CITY
    city = p.get('CITY')
    if not city:
        city = p.get('location', {}).get('cityName')

    # PRICE (Handling the complex structure)
    max_price = p.get('MAX_PRICE')
    min_price = p.get('MIN_PRICE')
    
    # If standard price is missing, check the nested 'price' dictionary
    if not max_price:
        max_price = p.get('price', {}).get('max')
    if not min_price:
        min_price = p.get('price', {}).get('min')
        
    # AREA (Handling nested configSummary)
    max_area = p.get('MAX_AREA')
    min_area = p.get('MIN_AREA')
    
    if not max_area:
        # Dig into configSummary -> cards -> [0] -> area -> max
        cards = p.get('configSummary', {}).get('cards', [])
        if cards:
            max_area = cards[0].get('area', {}).get('max')
            min_area = cards[0].get('area', {}).get('min')

    # LOCATION COORDINATES
    lat = p.get('MAP_DETAILS', {}).get('LATITUDE')
    lon = p.get('MAP_DETAILS', {}).get('LONGITUDE')
    
    if not lat:
        lat = p.get('location', {}).get('latitude')
        lon = p.get('location', {}).get('longitude')

    # --- SAVE ROW ---
    extracted_data.append({
        'Property Name': name,
        'City': city,
        'Locality': locality,
        'Min Price': min_price,
        'Max Price': max_price,
        'Min Area': min_area,
        'Max Area': max_area,
        'Latitude': lat,
        'Longitude': lon
    })

# 3. Save to CSV
df = pd.DataFrame(extracted_data)
df.to_csv('final_result_fixed.csv')