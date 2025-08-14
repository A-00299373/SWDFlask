from flask import Flask, render_template
import requests
from get_address import address
from get_country import country
from get_distance import disc
from get_iss import iss_loc
from get_weather import get_weather_data

app = Flask(__name__)


@app.route('/')
def index():
    #Distance from ISS to home

    # Get current ISS coordinates
    lat, lon = iss_loc()
    # Distance from home (259 Willow St, Sudbury)
    distance = disc(lat, lon, 46.4881834, -81.0077105)

    #Weather at ISS location

    # Get weather below ISS (temperature in Celsius and description)
    weather=get_weather_data(lat,lon)
    temp_c = round(weather["main"]["temp"] - 273.15,2)
    desc = weather["weather"][0]['description']

    #Country code and flag

    # Get country information at ISS location
    addr = address(lat,lon)

    if (addr["countryCode"]==""):
      print("the ISS is over water")
      flag = None
      CountryName = "Currently over water"
      capital = None
      area = None
    else:
      location = addr["countryCode"]
      CountryName = addr["countryName"]
      flag = country(location)[0]["flags"]["png"]
      capital = country(location)[0]["capital"][0]
      area = country(location)[0]["area"]
    return render_template('index.html', distance=distance, temp_c=temp_c, desc=desc, CountryName = CountryName, flag=flag, capital= capital, area=area, lat = lat, lon = lon)

if __name__ == '__main__':
  app.run(host='0.0.0.0', port=5000)
