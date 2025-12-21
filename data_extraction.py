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

for p in properties:
    try:
        PROPERT_NAME.append(p.get('PROP_NAME'))
    except:
        PROPERT_NAME.append(None)

    try:
        LOCALITY.append(p.get('LOCALITY'))
    except:
        LOCALITY.append(None)

    try:
        CITY.append(p.get('CITY'))
    except:
        CITY.append(None)

    try:
        MAX_PRICE.append(p.get('MAX_PRICE'))
    except:
        MAX_PRICE.append(None)

    try:
        MIN_PRICE.append(p.get('MIN_PRICE'))
    except:
        MIN_PRICE.append(None)

    try:
        PRICE_PER_UNIT_AREA.append(p.get('PRICE_PER_UNIT_AREA'))
    except:
        PRICE_PER_UNIT_AREA.append(None)

    try:
        LATITUDE.append(p.get('MAP_DETAILS').get('LATITUDE'))
    except:
        LATITUDE.append(None)

    try:
        LONGITUDE.append(p.get('MAP_DETAILS').get('LONGITUDE'))
    except:
        LONGITUDE.append(None)

    try:
        MAX_AREA.append(p.get('MAX_AREA'))
    except:
        MAX_AREA.append(None)

    try:
        MIN_AREA.append(p.get('MIN_AREA'))
    except:
        MIN_AREA.append(None)



data = {
    'PROPERT_NAME': PROPERT_NAME,
    'LOCALITY': LOCALITY,
    'CITY': CITY,
    'MAX_PRICE': MAX_PRICE,
    'MIN_PRICE': MIN_PRICE,
    'PRICE_PER_UNIT_AREA': PRICE_PER_UNIT_AREA,
    'LATITUDE': LATITUDE,
    'LONGITUDE': LONGITUDE,
    'MAX_AREA': MAX_AREA,
    'MIN_AREA': MIN_AREA
}

df = pd.DataFrame(data=data)
df.to_csv('final_result.csv')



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