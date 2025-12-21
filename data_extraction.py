import json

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
    

