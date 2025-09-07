# 🛡️ Cybersecurity Honeypot Dashboard

A comprehensive dashboard for monitoring and visualizing cybersecurity attacks captured by honeypots. This project combines a FastAPI backend, Next.js frontend, and Cowrie honeypot to provide real-time insights into attack patterns and origins.

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Cowrie        │    │   FastAPI       │    │   Next.js       │
│   Honeypot      │───▶│   Backend       │◀───│   Frontend      │
│   (Docker)      │    │   (Python)      │    │   (React)       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
        │                       │                       │
        │                       │                       │
        ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Attack Logs   │    │   SQLite DB     │    │   Dashboard     │
│   (JSON)        │    │   + GeoIP       │    │   (Charts)      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.9+
- Node.js 18+
- npm or yarn

### 1. Backend Setup

```bash
cd server
pip install -r requirements.txt

# Optional: Download GeoLite2 database for IP geolocation
# Go to https://dev.maxmind.com/geoip/geoip2/geolite2/
# Download GeoLite2-City.mmdb and place in server directory

python main.py
```

The API will be available at `http://localhost:8000`

### 2. Frontend Setup

```bash
cd client
npm install
npm run dev
```

The dashboard will be available at `http://localhost:3000`

### 3. Honeypot Setup

```bash
cd honeypot
docker-compose up -d
```

This will start:
- Cowrie SSH/Telnet honeypot on ports 2222 and 2223
- Log forwarder that sends attack data to the backend API

## 📊 Features

### Dashboard Components

- **Stats Cards**: Total attacks, unique IPs, protocols, countries
- **Time Series Chart**: Attacks over time with configurable time ranges
- **Country Chart**: Top 10 attacking countries (horizontal bar chart)
- **World Map**: Interactive map showing attack origins with markers
- **Recent Attacks Table**: Latest attack attempts with details

### Data Collection

- **Real-time Log Processing**: Automatic parsing of Cowrie JSON logs
- **GeoIP Integration**: IP address to geographical location mapping
- **Multiple Protocols**: SSH, Telnet, and extensible for more
- **Attack Classification**: Login attempts, brute force, scans, exploits

### API Endpoints

- `POST /logs` - Receive new attack logs
- `GET /attacks` - Get recent attack attempts
- `GET /stats` - Get aggregated statistics
- `GET /attacks/time-series` - Get time series data for charts
- `GET /health` - Health check

## 🔧 Configuration

### Backend Configuration

The backend uses SQLite for simplicity but can be easily extended to PostgreSQL or MySQL. GeoIP functionality requires the MaxMind GeoLite2 database.

### Honeypot Configuration

The Cowrie honeypot is configured to:
- Listen on SSH port 2222 and Telnet port 2223
- Output logs in JSON format
- Forward logs to the backend API automatically

### Frontend Configuration

The frontend polls the backend API every 30 seconds by default. This can be configured in the dashboard component.

## 🚀 Deployment

### Backend Deployment

Deploy to platforms like:
- **Railway**: `railway deploy`
- **Render**: Connect GitHub repository
- **Heroku**: Use Procfile and requirements.txt

### Frontend Deployment

Deploy to platforms like:
- **Vercel**: `vercel --prod`
- **Netlify**: Connect GitHub repository
- **GitHub Pages**: Use GitHub Actions

### Honeypot Deployment

For production deployment:
1. Use a VPS (DigitalOcean, Linode, AWS EC2)
2. Ensure proper firewall configuration
3. Consider using a reverse proxy (nginx)
4. Set up log rotation and monitoring

## 🔒 Security Considerations

- **Network Isolation**: Run honeypot in isolated network
- **Access Control**: Implement authentication for dashboard
- **Data Privacy**: Be mindful of collected attack data
- **Legal Compliance**: Ensure compliance with local laws

## 📈 Monitoring & Alerts

The system can be extended with:
- Email/Slack notifications for attack spikes
- Automated threat intelligence feeds
- Integration with SIEM systems
- Custom alert rules and thresholds

## 🛠️ Development

### Project Structure

```
honeypot-dashboard/
├── server/                 # FastAPI backend
│   ├── main.py            # Main application
│   ├── requirements.txt   # Python dependencies
│   └── README.md         # Backend documentation
├── client/                # Next.js frontend
│   ├── src/
│   │   ├── app/          # App router pages
│   │   └── components/   # React components
│   └── package.json      # Node dependencies
├── honeypot/             # Cowrie honeypot setup
│   ├── docker-compose.yml
│   ├── Dockerfile
│   ├── log_forwarder.py
│   └── cowrie.cfg
└── README.md             # This file
```

### Adding New Features

1. **New Attack Types**: Extend the log parser in `log_forwarder.py`
2. **New Visualizations**: Add components in `client/src/components/`
3. **New API Endpoints**: Add routes in `server/main.py`
4. **New Protocols**: Configure additional honeypots

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## ⚠️ Disclaimer

This tool is for educational and research purposes only. Users are responsible for complying with applicable laws and regulations. The authors are not responsible for any misuse of this software.