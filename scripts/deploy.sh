#!/bin/bash

# Honeypot Dashboard Deployment Script

echo "🛡️ Honeypot Dashboard Deployment Script"
echo "========================================"

# Check if Railway CLI is installed
if ! command -v railway &> /dev/null; then
    echo "❌ Railway CLI not found. Installing..."
    npm install -g @railway/cli
fi

# Check if user is logged in to Railway
if ! railway whoami &> /dev/null; then
    echo "🔐 Please login to Railway:"
    railway login
fi

echo ""
echo "🚀 Deploying Backend to Railway..."
cd server

# Create railway.json if it doesn't exist
if [ ! -f railway.json ]; then
    cat > railway.json << EOF
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "python main.py",
    "healthcheckPath": "/health",
    "healthcheckTimeout": 100,
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
EOF
fi

# Deploy backend
railway up --detach

# Get the backend URL
BACKEND_URL=$(railway domain)
echo "✅ Backend deployed to: $BACKEND_URL"

cd ..

echo ""
echo "🎨 Deploying Frontend to Railway..."
cd client

# Create railway.json for frontend
cat > railway.json << EOF
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "npm run dev",
    "healthcheckPath": "/",
    "healthcheckTimeout": 100,
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
EOF

# Set environment variable for frontend
railway variables set NEXT_PUBLIC_API_URL=$BACKEND_URL

# Deploy frontend
railway up --detach

# Get the frontend URL
FRONTEND_URL=$(railway domain)
echo "✅ Frontend deployed to: $FRONTEND_URL"

cd ..

echo ""
echo "🎉 Deployment Complete!"
echo "======================"
echo "🖥️  Dashboard: $FRONTEND_URL"
echo "🔌 Backend API: $BACKEND_URL"
echo "📊 API Docs: $BACKEND_URL/docs"
echo "❤️  Health Check: $BACKEND_URL/health"
echo ""
echo "🔧 Next Steps:"
echo "1. Test your dashboard at $FRONTEND_URL"
echo "2. Set up your honeypot to send logs to $BACKEND_URL/logs"
echo "3. Monitor your deployment in Railway dashboard"
echo ""
echo "🛡️ Your honeypot dashboard is now live and ready to monitor attacks!"
