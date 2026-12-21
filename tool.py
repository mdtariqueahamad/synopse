import json
from datetime import datetime
import requests
from Utilities.utilities import log


def get_time():
    return datetime.now()

def get_weather(city):
    url = f"https://wttr.in/{city}?format=2"
    response = requests.get(url, timeout=5)
    response.raise_for_status() #this wil raise HTTPerror if any issue
    return response.text

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "Get the current local date and time, use only when user asked for current time or date.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Fetch and return weather details of the city name provided.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name whose weather you wants."

                    }
                },
                "required": ["city"]
            }
        }
    }
]

#making dictionary like unordered_map ans storing fnxm with key(name in string)
Name_to_function = {
    "get_time": get_time,
    "get_weather": get_weather
}

def toolCall(calls):
    try:
        func = Name_to_function[calls.function.name]
        args = json.loads(calls.function.arguments or "{}")
    
        log(f"🔧Requested {calls.function.name} with arguments {args}")
    
        result = func(**args)
        log(f"  ↪{result}")
    
    except Exception as e:
        result = f"Error from our side {e}"

    return str(result)