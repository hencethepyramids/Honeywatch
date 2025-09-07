# 🧪 Testing Your Honeypot Dashboard

## 🚀 Quick Start

### 1. **Start All Services**
```bash
./start-everything.sh
```

This script will:
- ✅ Clean up any existing processes
- ✅ Start backend API (port 8000)
- ✅ Start stats API (port 8001) 
- ✅ Start frontend (port 3000)
- ✅ Test all services
- ✅ Show you the URLs

### 2. **Generate Test Data**
In a new terminal window:
```bash
python test_data.py
```

This will create attack logs with mock coordinates for testing.

### 3. **View Your Dashboard**
Open your browser and go to: **http://localhost:3000**

## 🔍 What You Should See

### **Stats Cards (Top Row)**
- **Total Attacks**: Number of attack attempts
- **Unique IPs**: Number of unique attacking IPs
- **Protocols**: Number of different protocols used
- **Countries**: Number of different countries (should show > 0 after generating data)

### **Charts and Visualizations**
- **Attacks Over Time**: Line chart showing attack frequency
- **Top Attacking Countries**: Bar chart of countries
- **Attack Origins Map**: World map with attack markers
- **Recent Attacks**: Table of latest attack attempts

## 🗺️ **Map Testing**

The map should now show attack markers because:
1. ✅ Fixed mock coordinate generation in backend
2. ✅ Fixed map component import errors
3. ✅ Fixed CORS issues
4. ✅ Fixed database connection problems

**Expected Map Behavior**:
- Each IP gets assigned to a consistent global region
- Markers appear on the world map
- Click markers to see attack details
- Map shows "X locations" in the title

## 🐛 **Troubleshooting**

### **If Dashboard Shows Empty/No Data**:
1. **Check Services**: Make sure all 3 services are running
2. **Generate Data**: Run `python test_data.py`
3. **Refresh Browser**: Hard refresh (Ctrl+F5 or Cmd+Shift+R)
4. **Check Console**: Open browser dev tools for errors

### **If Map Shows "0 locations"**:
1. **Generate New Data**: Old data has null coordinates
2. **Check Backend**: Ensure backend is running on port 8000
3. **Check API**: Test `curl http://localhost:8000/attacks?limit=1`

### **If Services Won't Start**:
1. **Kill All Processes**: `pkill -f python && pkill -f next`
2. **Check Ports**: `lsof -i :8000 -i :8001 -i :3000`
3. **Restart**: Run `./start-everything.sh` again

## 📊 **API Testing**

### **Test Backend API**:
```bash
curl http://localhost:8000/health
curl http://localhost:8000/attacks?limit=5
```

### **Test Stats API**:
```bash
curl http://localhost:8001/stats
```

### **Test Frontend**:
```bash
curl http://localhost:3000
```

## 🎯 **Success Indicators**

✅ **All Services Running**: No connection errors  
✅ **Stats Cards Populated**: Numbers > 0  
✅ **Map Shows Markers**: "X locations" where X > 0  
✅ **Charts Display Data**: Lines, bars, and tables populated  
✅ **No Console Errors**: Clean browser console  
✅ **Real-time Updates**: Data refreshes every 30 seconds  

## 🚀 **Next Steps**

Once everything is working:
1. **Deploy to Cloud**: See `docs/DEPLOYMENT_GUIDE.md`
2. **Add Real Honeypot**: See `docs/USAGE_GUIDE.md`
3. **Customize Dashboard**: Modify components in `client/src/components/`

Your honeypot dashboard should now be fully functional! 🛡️✨
