#!/bin/bash

echo "🔧 Fixing and Starting Honeypot Dashboard..."

# Kill all existing processes
echo "🧹 Killing existing processes..."
pkill -f "python main.py" 2>/dev/null
pkill -f "python simple_stats.py" 2>/dev/null
pkill -f "next" 2>/dev/null
sleep 2

# Check if ports are free
echo "🔍 Checking ports..."
if lsof -i :8000 > /dev/null 2>&1; then
    echo "❌ Port 8000 is still in use, killing process..."
    lsof -ti:8000 | xargs kill -9 2>/dev/null
fi

if lsof -i :8001 > /dev/null 2>&1; then
    echo "❌ Port 8001 is still in use, killing process..."
    lsof -ti:8001 | xargs kill -9 2>/dev/null
fi

if lsof -i :3000 > /dev/null 2>&1; then
    echo "❌ Port 3000 is still in use, killing process..."
    lsof -ti:3000 | xargs kill -9 2>/dev/null
fi

sleep 2

# Start backend API
echo "🔧 Starting backend API..."
cd server
source venv/bin/activate
nohup python main.py > ../logs/backend.log 2>&1 &
BACKEND_PID=$!
cd ..

# Start stats API
echo "📊 Starting stats API..."
cd server
source venv/bin/activate
nohup python simple_stats.py > ../logs/stats.log 2>&1 &
STATS_PID=$!
cd ..

# Start frontend
echo "🎨 Starting frontend..."
cd client
nohup npm run dev > ../logs/frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..

# Wait for services to start
echo "⏳ Waiting for services to start..."
sleep 8

# Test services
echo "🧪 Testing services..."

# Test backend
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ Backend API is running on port 8000"
else
    echo "❌ Backend API failed to start"
    echo "Backend log:"
    tail -5 logs/backend.log
fi

# Test stats API
if curl -s http://localhost:8001/stats > /dev/null 2>&1; then
    echo "✅ Stats API is running on port 8001"
else
    echo "❌ Stats API failed to start"
    echo "Stats log:"
    tail -5 logs/stats.log
fi

# Test frontend
if curl -s http://localhost:3000 > /dev/null 2>&1; then
    echo "✅ Frontend is running on port 3000"
else
    echo "❌ Frontend failed to start"
    echo "Frontend log:"
    tail -5 logs/frontend.log
fi

echo ""
echo "🎉 Setup complete!"
echo "📱 Dashboard: http://localhost:3000"
echo "🔧 Backend API: http://localhost:8000"
echo "📊 Stats API: http://localhost:8001"
echo ""
echo "📝 Logs are in: logs/ directory"
echo ""
echo "🧪 To test with data, run: python test_data.py"
