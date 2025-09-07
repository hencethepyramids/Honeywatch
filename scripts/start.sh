#!/bin/bash

# Honeypot Dashboard Startup Script

echo "🛡️ Starting Honeypot Dashboard..."

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Start the backend
echo "🚀 Starting FastAPI backend..."
cd server
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py &
BACKEND_PID=$!
cd ..

# Wait for backend to start
echo "⏳ Waiting for backend to start..."
sleep 5

# Start the frontend
echo "🎨 Starting Next.js frontend..."
cd client
npm install
npm run dev &
FRONTEND_PID=$!
cd ..

# Start the honeypot
echo "🐝 Starting Cowrie honeypot..."
cd honeypot
mkdir -p cowrie-data
docker-compose up -d
cd ..

echo "✅ All services started!"
echo ""
echo "📊 Dashboard: http://localhost:3000"
echo "🔌 API: http://localhost:8000"
echo "📖 API Docs: http://localhost:8000/docs"
echo "🐝 Honeypot SSH: localhost:2222"
echo "🐝 Honeypot Telnet: localhost:2223"
echo ""
echo "Press Ctrl+C to stop all services"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    cd honeypot
    docker-compose down
    cd ..
    echo "✅ All services stopped"
    exit 0
}

# Trap Ctrl+C
trap cleanup SIGINT

# Wait for user to stop
wait
