import requests
import json

def curse(url, region):
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        holiday = data[region]["events"]
        output = ""
        for holiday in holiday:
            if holiday["date"].startswith("2024"):
                output += str(holiday['date']) + " : " + str(holiday['title']) + "; " 

        return output        
    except requests.exceptions.RequestException as e:
        return f"Error: {e.__class__.__name__}"

