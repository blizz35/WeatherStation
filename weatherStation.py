'''
Created on Apr 26, 2026

@author: sara

this pulls from weather.gov to gather the current forecast and prints:
     the current temperature
     short forecast description
     chance of rain
'''

import requests
import json

if __name__ == '__main__':
    api_url = "https://api.weather.gov/"
    
    response = requests.get("https://api.weather.gov/gridpoints/EAX/115,117/forecast").text
    alertResponse = requests.get("https://api.weather.gov/alerts/active?area=KS").json()
    formatResponse = json.loads(response)
    foo = formatResponse["properties"]["periods"][0]
    bar = foo["probabilityOfPrecipitation"]
    print("temperature:", foo["temperature"], "F")
    print(foo["shortForecast"])
    print(bar["value"], "% chance of rain")    