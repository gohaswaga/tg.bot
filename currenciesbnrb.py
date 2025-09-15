import requests
import json

def curse(url):
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        output = str(data["Cur_Scale"]) +  ' ' + str(data["Cur_Name"]) + " = " + str(data["Cur_OfficialRate"]) + " BYN"
        return output        
    except requests.exceptions.RequestException as e:
        return f"Error: {e.__class__.__name__}"


