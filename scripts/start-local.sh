#!/bin/bash

# Honeypot Dashboard Local Development Startup Script

echo "🛡️ Starting Honeypot Dashboard Locally..."
echo "========================================"

# Function to check if a port is in use
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null ; then
        echo "⚠️  Port $1 is already in use"
        return 1
    else
        return 0
    fi
}

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping all services..."
    pkill -f "python main.py" 2>/dev/null
    pkill -f "python simple_stats.py" 2>/dev/null
    pkill -f "next dev" 2>/dev/null
    echo "✅ All services stopped"
    exit 0
}

# Trap Ctrl+C
trap cleanup SIGINT

# Check if ports are available
echo "🔍 Checking ports..."
if ! check_port 8000; then
    echo "❌ Port 8000 is in use. Please stop the service using this port."
    exit 1
fi

if ! check_port 8001; then
    echo "❌ Port 8001 is in use. Please stop the service using this port."
    exit 1
fi

if ! check_port 3000; then
    echo "❌ Port 3000 is in use. Please stop the service using this port."
    exit 1
fi

echo "✅ All ports are available"

# Start Backend API
echo ""
echo "🚀 Starting Backend API (Port 8000)..."
cd server
source venv/bin/activate
python main.py &
BACKEND_PID=$!
cd ..

# Wait for backend to start
sleep 3

# Check if backend started successfully
if ! curl -s http://localhost:8000/health > /dev/null; then
    echo "❌ Backend failed to start"
    cleanup
    exit 1
fi

echo "✅ Backend API started successfully"

# Start Stats API
echo ""
echo "📊 Starting Stats API (Port 8001)..."
cd server
source venv/bin/activate
python simple_stats.py &
STATS_PID=$!
cd ..

# Wait for stats API to start
sleep 2

# Check if stats API started successfully
if ! curl -s http://localhost:8001/stats > /dev/null; then
    echo "❌ Stats API failed to start"
    cleanup
    exit 1
fi

echo "✅ Stats API started successfully"

# Start Frontend
echo ""
echo "🎨 Starting Frontend Dashboard (Port 3000)..."
cd client
npm run dev &
FRONTEND_PID=$!
cd ..

# Wait for frontend to start
sleep 5

echo ""
echo "🎉 All services started successfully!"
echo "====================================="
echo ""
echo "📊 Dashboard: http://localhost:3000"
echo "🔌 Backend API: http://localhost:8000"
echo "📈 Stats API: http://localhost:8001"
echo "📖 API Docs: http://localhost:8000/docs"
echo "❤️  Health Check: http://localhost:8000/health"
echo ""
echo "🧪 Generate test data: python3 test_data.py"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for user to stop
wait
