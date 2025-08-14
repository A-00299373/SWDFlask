import urllib.request
import json


def get_weather_data(lat,lon):

  key = '29720e019fa2723554150d19fce4993e'
  url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={key}"
  request = urllib.request.urlopen(url)
  result = json.loads(request.read())
  return result
