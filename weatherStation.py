'''
Created on Apr 26, 2026

@author: sara

this pulls from weather.gov to gather the current forecast and prints:
     the current temperature
     short forecast description
     chance of rain
     
     long forecast
     
     icon for the weather
     
     timestamp of last update and when this forecast expires
     
     
     next steps:
         shopping:
             arduino with wifi
             e-ink screen (~2.5in) 
             button to toggle between short and long forecast?
                might not need - screen may display ~4 rows of 80 column text readably
             battery
             usb-c charging
         
        need to figure out how to integrate this into an arduino
        schedule it to update hourly? 4-6x daily?
        implement battery monitor
        download image from icon URL and set it into display
        3d print case
        magnet to fridge or kickstand?
        
        possibly:
        add weather alerts?
        
'''

import requests
import json
import textwrap
import datetime

if __name__ == '__main__':
    api_url = "https://api.weather.gov/"
    
    response = requests.get("https://api.weather.gov/gridpoints/EAX/115,117/forecast").text
    # alertResponse = requests.get("https://api.weather.gov/alerts/active?area=KS").text
     
'''
pulling in current weather conditions for the next up to 6 hours
prints temperature, short forecast, chance of rain as a percentage
'''
    
weatherFull = json.loads(response)
currentWeather = weatherFull["properties"]["periods"][0]
chanceOfRain = currentWeather["probabilityOfPrecipitation"]
weatherIcon = currentWeather["icon"]
    
print("Our weather for:", currentWeather["name"])
print("temperature:", str(currentWeather["temperature"]) + "°F")
print(currentWeather["shortForecast"])
print(str(chanceOfRain["value"]) + "% chance of rain")    
print()
print(textwrap.fill(currentWeather["detailedForecast"], width = 80)) # prints the long forecast formatted for an 80 column display
print()
# print(currentWeather["icon"])
# print()
print("Forecast updated at:", datetime.datetime.now().strftime("%H:%M"))
print("Forecast valid until:", currentWeather["endTime"][11:16])
    
    # alerts = json.loads(alertResponse)
    #
    # foo = json.dumps(alerts["features"])
    # print(foo)
    # i = 0
    # while i < len(foo) + 0:
    #     if foo[i] == "properties":
    #         bar = foo[i]
    #         print(bar)
    #     # print(foo[i])
    #     i = i + 1
    # joCoAlert = foo["properties"]
    # i = 0
    # while i < len(joCoAlert):
    #     for foo in joCoAlert[i]:
    #         print(foo, ":", joCoAlert[i][foo])
    # print(joCoAlert)
