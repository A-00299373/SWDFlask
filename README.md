# SWDFlask — ISS Tracker (Flask)

A small Flask app that tracks the **International Space Station (ISS)** in real time and shows:
- the **distance** from the ISS to a fixed “home” location,
- the **reverse-geocoded country** currently below the ISS (with **flag**, **capital**, **area**),
- the **current weather** below the ISS (temperature & conditions),
- the **ISS latitude/longitude**.

The UI is rendered with a single Jinja2 template at `/templates/index.html`.

---

## ✨ Features

- **Live ISS location** via `http://api.open-notify.org/iss-now.json`
- **Distance calculation** (km) using `geopy.distance`
- **Reverse geocode to country** with BigDataCloud
- **Country details & flag** from Rest Countries API
- **Weather below ISS** from OpenWeatherMap
- Clean, single-page UI

---

## 🧱 Tech Stack

- **Python** 3.10+
- **Flask** (routing & templating)
- **Jinja2** templates
- **geopy** (distance)
- **urllib/request** & **requests** (HTTP calls)

External APIs used:
- Open Notify (ISS position)
- BigDataCloud Reverse Geocode
- Rest Countries
- OpenWeatherMap

---
