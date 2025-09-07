# Honeypot Dashboard Backend

FastAPI backend for the cybersecurity honeypot dashboard.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Download GeoLite2 database (optional, for IP geolocation):
   - Go to https://dev.maxmind.com/geoip/geoip2/geolite2/
   - Download GeoLite2-City.mmdb
   - Place it in the server directory

3. Run the server:
```bash
python main.py
```

The API will be available at http://localhost:8000

## API Endpoints

- `POST /logs` - Receive new attack logs from honeypot
- `GET /attacks` - Get recent attack attempts
- `GET /stats` - Get aggregated statistics
- `GET /attacks/time-series` - Get time series data for charts
- `GET /health` - Health check

## Database

Uses SQLite database (`honeypot.db`) with the following schema:
- `attacks` table with fields: id, timestamp, ip, protocol, attack_type, username, password, country, city, latitude, longitude, raw_log

## GeoIP Integration

The system automatically resolves IP addresses to geographical locations using the MaxMind GeoLite2 database. If the database is not available, attacks will be recorded with "Unknown" location.
