import requests
import json

def curse(url):
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        output = str(data[0]["name"]) + " = " + str(data[0]["price_usd"]) + "  in dollar USA " + "(change per 1 hour: " + str(data[0]["percent_change_1h"]) + ", change per 24 hour: " + str(data[0]["percent_change_24h"]) + " )"

        return output        
    except requests.exceptions.RequestException as e:
        return f"Error: {e.__class__.__name__}"
