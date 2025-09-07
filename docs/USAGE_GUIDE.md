# 🛡️ Honeypot Dashboard - Usage Guide

## 🚀 Quick Start

### 1. Start All Services

Open **3 terminal windows** and run these commands:

**Terminal 1 - Main Backend API:**
```bash
cd server
source venv/bin/activate
python main.py
```

**Terminal 2 - Stats API:**
```bash
cd server
source venv/bin/activate
python simple_stats.py
```

**Terminal 3 - Frontend Dashboard:**
```bash
cd client
npm run dev
```

### 2. Access Your Dashboard

- **🖥️ Dashboard**: http://localhost:3000
- **📊 API Docs**: http://localhost:8000/docs
- **📈 Stats API**: http://localhost:8001/stats
- **❤️ Health Check**: http://localhost:8000/health

### 3. Generate Test Data (Optional)

```bash
python3 test_data.py
```

## 📊 Dashboard Features

### Stats Cards
- **Total Attacks**: Number of recorded attacks
- **Unique IPs**: Number of unique attacking IPs
- **Protocols**: Number of different protocols attacked
- **Countries**: Number of different countries (with GeoIP)

### Charts & Visualizations
- **Time Series Chart**: Attacks over time (6h, 24h, 3d, 1w)
- **Country Chart**: Top 10 attacking countries
- **World Map**: Interactive map with attack markers
- **Recent Attacks**: Latest 10 attack attempts

### Real-time Updates
- Dashboard auto-refreshes every 30 seconds
- Configurable refresh intervals (10s, 30s, 1m, 5m)
- Live data from your honeypot

## 🔧 API Endpoints

### Main API (Port 8000)
- `POST /logs` - Receive new attack logs
- `GET /attacks` - Get recent attacks
- `GET /attacks/time-series` - Get time series data
- `GET /health` - Health check

### Stats API (Port 8001)
- `GET /stats` - Get aggregated statistics

## 🐝 Honeypot Integration

### Using Cowrie Honeypot

1. **Start Honeypot:**
```bash
cd honeypot
docker-compose up -d
```

2. **Configure Log Forwarding:**
The log forwarder automatically sends attack data to your API.

3. **Access Honeypot:**
- SSH: `ssh user@localhost -p 2222`
- Telnet: `telnet localhost 2223`

### Manual Log Entry

Send attack data via API:
```bash
curl -X POST http://localhost:8000/logs \
  -H "Content-Type: application/json" \
  -d '{
    "ip": "192.168.1.100",
    "protocol": "ssh",
    "attack_type": "login_attempt",
    "username": "admin",
    "password": "password123"
  }'
```

## 🎯 Use Cases

### 1. Security Monitoring
- Monitor real-time attack attempts
- Track attack patterns and trends
- Identify common attack vectors

### 2. Threat Intelligence
- Analyze attacker behavior
- Geographic attack distribution
- Protocol-specific threats

### 3. Research & Education
- Study attack methodologies
- Understand threat landscape
- Security awareness training

## 🔍 Troubleshooting

### Services Not Starting
```bash
# Check if ports are in use
lsof -i :8000 -i :8001 -i :3000

# Kill existing processes
pkill -f "python main.py"
pkill -f "python simple_stats.py"
pkill -f "next dev"
```

### Database Issues
```bash
# Check database file
ls -la server/honeypot.db

# Reset database (WARNING: deletes all data)
rm server/honeypot.db
```

### Frontend Issues
```bash
# Clear Next.js cache
cd client
rm -rf .next
npm run dev
```

## 📱 Mobile Access

The dashboard is fully responsive and works on:
- 📱 Mobile phones
- 📱 Tablets
- 💻 Desktop computers
- 🖥️ Large monitors

## 🔒 Security Considerations

- Dashboard is currently open (no authentication)
- Consider adding login for production use
- Honeypot should be in isolated network
- Regular security updates recommended

## 📊 Data Export

### Export Attack Data
```bash
# Get all attacks as JSON
curl http://localhost:8000/attacks?limit=1000 > attacks.json

# Get statistics
curl http://localhost:8001/stats > stats.json
```

### Database Access
```bash
# Use SQLite to query database directly
cd server
sqlite3 honeypot.db
.tables
SELECT * FROM attacks LIMIT 10;
```

## 🎨 Customization

### Modify Dashboard
- Edit components in `client/src/components/`
- Update styling in Tailwind CSS classes
- Add new charts or visualizations

### Extend API
- Add new endpoints in `server/main.py`
- Modify database schema in SQLAlchemy models
- Add new data processing logic

### Configure Honeypot
- Edit `honeypot/cowrie.cfg` for honeypot settings
- Modify `honeypot/log_forwarder.py` for log processing
- Add new protocols or attack types

## 📈 Performance Tips

- Use database indexes for large datasets
- Implement caching for frequently accessed data
- Consider database connection pooling
- Monitor memory usage with large attack volumes

## 🆘 Getting Help

If you encounter issues:
1. Check the terminal output for error messages
2. Verify all services are running on correct ports
3. Check database file permissions
4. Review API documentation at `/docs`

Your honeypot dashboard is now ready to monitor real-world cyber attacks! 🛡️
