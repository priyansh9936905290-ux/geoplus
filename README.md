# 🛰️ GeoPulse — Real-Time Telemetry & Fleet Intelligence Platform

> **Engineered by Priya** | Full-Stack Location Intelligence & Real-Time Tracking Solution

GeoPulse is a high-performance, real-time GPS telemetry and fleet intelligence web application built with **Django**, **Django REST Framework**, and **Leaflet.js**. It features a modern dark-mode glassmorphism interface, multi-asset live movement simulation, glowing polyline trajectory rendering, and telemetry data export capabilities.

---

## 🌟 Key Features

- **📍 Real-Time GPS Telemetry Tracking**: Live map view of active fleet assets using OpenStreetMap and CartoDB Dark Matter tiles.
- **⚡ Dynamic Theme Engine**: Toggle between **Midnight Cyber**, **Tactical Emerald**, and **Violet Aurora** visual themes seamlessly.
- **🎮 Multi-Asset Live Movement Simulator**: Automated GPS telemetry generator simulating realistic movement for multiple assets (transporters, drones, emergency vehicles).
- **📊 Real-Time Analytics & Logs**: Monitor speed (km/h), accuracy radius, GPS coordinates, and view live telemetry history logs.
- **📥 CSV Data Export**: Export recorded telemetry logs directly to CSV format for reporting and analysis.
- **🔌 RESTful API Integration**: Powered by Django REST Framework endpoints for seamless IoT & mobile device telemetry ingestion.

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| **Backend Framework** | Django 6.0 |
| **API Layer** | Django REST Framework |
| **Database** | SQLite 3 |
| **Mapping Engine** | Leaflet.js |
| **Map Tiles** | CartoDB Dark Matter |
| **UI & Styling** | HTML5, Modern Vanilla CSS3, Glassmorphism, FontAwesome 6 |
| **Fonts** | Google Fonts (Outfit & JetBrains Mono) |

---

## 🚀 Quick Start (Local Setup)

### 1. Clone the Repository
```bash
git clone <your-github-repo-url>
cd live-location-tracker-master
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Admin Account (Optional)
```bash
python manage.py createsuperuser
```

### 5. Launch Development Server
```bash
python manage.py runserver
```

Open **`http://127.0.0.1:8000/`** in your web browser to launch the GeoPulse dashboard!

---

## 📡 API Endpoints

- **`GET /api/v1/location/`** — Retrieve all recorded location pings.
- **`POST /api/v1/location/location/`** — Ingest new location telemetry ping.

```json
{
  "deviceID": "Vehicle-Alpha",
  "lat": "18.5204",
  "long": "73.8567",
  "speed": "48.5",
  "accuracy": "2.8",
  "timestamp": "1700000000"
}
```

---

## 🌐 Hosting & Cloud Deployment

This project can be deployed for free on cloud hosting services like **Render.com**, **PythonAnywhere**, or **Railway**:

1. Push your repository to **GitHub**.
2. Create a free account on **Render.com**.
3. Select **New Web Service** and connect your GitHub repository.
4. Set Build Command to `pip install -r requirements.txt` and Start Command to `gunicorn livelocationtracker.wsgi:application`.
