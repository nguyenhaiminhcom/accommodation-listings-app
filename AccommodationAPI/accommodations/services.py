import os

import requests
def search_location(address):
    BASE_URL = 'https://api.geoapify.com/v1/geocode/search'
    API_KEY = os.getenv('GEOCODING_API_KEY', '')
    params = {
        'text': address,
        'apiKey': API_KEY
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()['features'][0]['properties']
    print(data)
    return data['lat'], data['lon']

# search_location("330 Cao Lo, Phường 4, Quận 8, Thành phố Hồ Chí Minh")
