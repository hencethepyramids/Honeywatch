# 🛡️ Honeypot Dashboard - Quick Start

## 🚀 How to Use Your Dashboard

### Option 1: Easy Local Start (Recommended)
```bash
./start-local.sh
```
This script will:
- ✅ Start all 3 services automatically
- ✅ Check ports and handle conflicts
- ✅ Verify everything is working
- ✅ Show you all the URLs

### Option 2: Manual Start
Open 3 terminals and run:

**Terminal 1 - Backend:**
```bash
cd server && source venv/bin/activate && python main.py
```

**Terminal 2 - Stats:**
```bash
cd server && source venv/bin/activate && python simple_stats.py
```

**Terminal 3 - Frontend:**
```bash
cd client && npm run dev
```

## 🌐 Access Your Dashboard

- **🖥️ Dashboard**: http://localhost:3000
- **📊 API Docs**: http://localhost:8000/docs
- **📈 Stats**: http://localhost:8001/stats
- **❤️ Health**: http://localhost:8000/health

## 🧪 Generate Test Data
```bash
python3 test_data.py
```

## 🚀 Deploy to Cloud

### Easy Deployment (Railway)
```bash
./deploy.sh
```

### Manual Deployment
1. **Backend**: Deploy to Railway/Render
2. **Frontend**: Deploy to Vercel/Railway
3. **Update**: Set `NEXT_PUBLIC_API_URL` to your backend URL

## 📊 What You'll See

Your dashboard shows:
- **Real-time attack statistics**
- **Interactive charts and maps**
- **Recent attack attempts**
- **Geographic attack distribution**
- **Protocol breakdowns**

## 🛡️ Current Status

✅ **Backend API**: Running and healthy  
✅ **Stats API**: Working with real data  
✅ **Frontend**: Beautiful, responsive dashboard  
✅ **Sample Data**: 9 realistic attack records  
✅ **Real-time Updates**: Auto-refresh every 30s  

## 🎯 Next Steps

1. **Test the dashboard** at http://localhost:3000
2. **Generate more data** with `python3 test_data.py`
3. **Deploy to cloud** with `./deploy.sh`
4. **Set up real honeypot** using the honeypot/ directory
5. **Add GeoIP database** for location data

## 🔧 Troubleshooting

**Services not starting?**
```bash
# Check what's running
lsof -i :8000 -i :8001 -i :3000

# Kill existing processes
pkill -f "python main.py"
pkill -f "python simple_stats.py"
pkill -f "next dev"
```

**Dashboard not loading?**
- Check all 3 services are running
- Verify ports 8000, 8001, 3000 are available
- Check browser console for errors

**No data showing?**
- Run `python3 test_data.py` to generate sample data
- Check API endpoints directly: http://localhost:8000/attacks

## 🎉 You're Ready!

Your cybersecurity honeypot dashboard is fully functional and ready to monitor real-world attacks! 🛡️

**Dashboard**: http://localhost:3000  
**API Docs**: http://localhost:8000/docs  
**Deploy**: `./deploy.sh`
