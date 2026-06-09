import requests
import json
import os
from dotenv import load_dotenv



def get_geo_ids(city_name):

    try:
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
        response = requests.get(url)
        response.raise_for_status()
        if response.status_code == 200:
            # تبدیل پاسخ به دیکشنری پایتون
            data = response.json()
            
            # چاپ کل دیکشنری به صورت JSON زیبا (مرتب و خوانا)
            # print("\n=== API response in json ===")
            # print(json.dumps(data, indent=4))

            lat = data['results'][0]['latitude']
            lon =  data['results'][0]['longitude']
        else:
            return None,None

            # print(f"{city_name} geo info is : lat: {lat} , lon : {lon}")
        return lat,lon
    except requests.exceptions.RequestException as e :
        raise e

if __name__ == "__main__":
    load_dotenv(dotenv_path="./.env")
    city_name = os.getenv("city_name") 
    lat,lon = get_geo_ids(city_name)
    print(f"{city_name} geo info is : lat: {lat:.2f} , lon : {lon:.2f}")

