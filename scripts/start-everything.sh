#!/bin/bash

echo "🚀 Starting Honeypot Dashboard Services..."

# Kill any existing processes
echo "🧹 Cleaning up existing processes..."
pkill -f "python main.py" 2>/dev/null
pkill -f "python simple_stats.py" 2>/dev/null
pkill -f "next" 2>/dev/null
sleep 2

# Start backend API
echo "🔧 Starting backend API (port 8000)..."
cd server
source venv/bin/activate
python main.py &
BACKEND_PID=$!
cd ..

# Start stats API
echo "📊 Starting stats API (port 8001)..."
cd server
source venv/bin/activate
python simple_stats.py &
STATS_PID=$!
cd ..

# Start frontend
echo "🎨 Starting frontend (port 3000)..."
cd client
npm run dev &
FRONTEND_PID=$!
cd ..

# Wait for services to start
echo "⏳ Waiting for services to start..."
sleep 5

# Test services
echo "🧪 Testing services..."
if curl -s http://localhost:8000/health > /dev/null; then
    echo "✅ Backend API is running"
else
    echo "❌ Backend API failed to start"
fi

if curl -s http://localhost:8001/stats > /dev/null; then
    echo "✅ Stats API is running"
else
    echo "❌ Stats API failed to start"
fi

if curl -s http://localhost:3000 > /dev/null; then
    echo "✅ Frontend is running"
else
    echo "❌ Frontend failed to start"
fi

echo ""
echo "🎉 All services started!"
echo "📱 Dashboard: http://localhost:3000"
echo "🔧 Backend API: http://localhost:8000"
echo "📊 Stats API: http://localhost:8001"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for user to stop
wait
