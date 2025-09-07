# 🚀 Honeypot Dashboard - Deployment Guide

## 🌐 Cloud Deployment Options

### Option 1: Railway (Recommended - Easy & Free)

Railway offers excellent free tier and easy deployment for both frontend and backend.

#### Backend Deployment (Railway)

1. **Create Railway Account:**
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub

2. **Deploy Backend:**
   ```bash
   # Install Railway CLI
   npm install -g @railway/cli
   
   # Login to Railway
   railway login
   
   # Deploy backend
   cd server
   railway init
   railway up
   ```

3. **Configure Environment Variables:**
   - In Railway dashboard, add environment variables:
   - `PORT=8000`
   - `DATABASE_URL=sqlite:///./honeypot.db`

4. **Update Database for Production:**
   ```python
   # In server/main.py, change to:
   SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./honeypot.db")
   ```

#### Frontend Deployment (Railway)

1. **Deploy Frontend:**
   ```bash
   cd client
   railway init
   railway up
   ```

2. **Configure Environment Variables:**
   - `NEXT_PUBLIC_API_URL=https://your-backend-url.railway.app`

### Option 2: Vercel (Frontend) + Railway (Backend)

#### Frontend on Vercel

1. **Deploy to Vercel:**
   ```bash
   # Install Vercel CLI
   npm install -g vercel
   
   # Deploy
   cd client
   vercel --prod
   ```

2. **Configure Environment Variables:**
   - In Vercel dashboard: `NEXT_PUBLIC_API_URL=https://your-backend-url.railway.app`

### Option 3: Render (Alternative)

#### Backend on Render

1. **Create Render Account:**
   - Go to [render.com](https://render.com)
   - Connect GitHub

2. **Deploy Backend:**
   - Create new "Web Service"
   - Connect your GitHub repo
   - Set build command: `cd server && pip install -r requirements.txt`
   - Set start command: `cd server && python main.py`
   - Set environment: `Python 3.11`

3. **Configure Environment Variables:**
   - `PORT=8000`
   - `DATABASE_URL=sqlite:///./honeypot.db`

#### Frontend on Render

1. **Deploy Frontend:**
   - Create new "Static Site"
   - Connect your GitHub repo
   - Set build command: `cd client && npm install && npm run build`
   - Set publish directory: `client/out`

## 🐳 Docker Deployment

### Create Dockerfiles

#### Backend Dockerfile
```dockerfile
# server/Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "main.py"]
```

#### Frontend Dockerfile
```dockerfile
# client/Dockerfile
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

RUN npm run build

EXPOSE 3000

CMD ["npm", "start"]
```

#### Docker Compose
```yaml
# docker-compose.yml
version: '3.8'

services:
  backend:
    build: ./server
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=sqlite:///./honeypot.db
    volumes:
      - ./data:/app/data

  frontend:
    build: ./client
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://localhost:8000
    depends_on:
      - backend

  honeypot:
    build: ./honeypot
    ports:
      - "2222:2222"
      - "2223:2223"
    depends_on:
      - backend
```

### Deploy with Docker
```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## 🔧 Production Configuration

### Backend Production Setup

1. **Update main.py for production:**
   ```python
   import os
   
   # Use environment variables
   SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./honeypot.db")
   HOST = os.getenv("HOST", "0.0.0.0")
   PORT = int(os.getenv("PORT", 8000))
   
   if __name__ == "__main__":
       uvicorn.run(app, host=HOST, port=PORT)
   ```

2. **Add production dependencies:**
   ```txt
   # server/requirements.txt
   fastapi==0.104.1
   uvicorn[standard]==0.24.0
   sqlalchemy==2.0.23
   geoip2==4.7.0
   python-multipart==0.0.6
   pydantic==2.5.0
   python-dateutil==2.8.2
   requests==2.31.0
   gunicorn==21.2.0  # For production WSGI server
   ```

3. **Create Procfile for Railway/Render:**
   ```
   web: cd server && python main.py
   ```

### Frontend Production Setup

1. **Update next.config.js:**
   ```javascript
   /** @type {import('next').NextConfig} */
   const nextConfig = {
     output: 'export',
     trailingSlash: true,
     images: {
       unoptimized: true
     }
   }
   
   module.exports = nextConfig
   ```

2. **Add environment variables:**
   ```bash
   # .env.local
   NEXT_PUBLIC_API_URL=https://your-backend-url.railway.app
   ```

## 🗄️ Database Options

### SQLite (Current - Good for small deployments)
- ✅ Simple setup
- ✅ No external dependencies
- ❌ Limited scalability
- ❌ No concurrent writes

### PostgreSQL (Recommended for production)
```python
# Update server/main.py
import os
from sqlalchemy import create_engine

# Use PostgreSQL in production
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./honeypot.db")

if DATABASE_URL.startswith("postgres"):
    engine = create_engine(DATABASE_URL)
else:
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
```

### Add PostgreSQL dependencies:
```txt
# server/requirements.txt
psycopg2-binary==2.9.7
```

## 🔒 Security Configuration

### Add Authentication
```python
# server/auth.py
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer

security = HTTPBearer()

def verify_token(token: str = Depends(security)):
    if token.credentials != "your-secret-token":
        raise HTTPException(status_code=401, detail="Invalid token")
    return token.credentials

# Add to protected endpoints
@app.get("/stats")
async def get_stats(token: str = Depends(verify_token)):
    # ... existing code
```

### Environment Variables for Security
```bash
# Production environment variables
SECRET_KEY=your-super-secret-key
DATABASE_URL=postgresql://user:pass@host:port/db
API_KEY=your-api-key
```

## 📊 Monitoring & Logging

### Add Logging
```python
# server/main.py
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.get("/stats")
async def get_stats():
    logger.info("Stats endpoint accessed")
    # ... existing code
```

### Health Checks
```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "version": "1.0.0",
        "database": "connected"
    }
```

## 🚀 Deployment Checklist

### Pre-Deployment
- [ ] Test all endpoints locally
- [ ] Update environment variables
- [ ] Configure database (SQLite → PostgreSQL)
- [ ] Add authentication if needed
- [ ] Update CORS settings for production domain

### Backend Deployment
- [ ] Deploy to Railway/Render
- [ ] Configure environment variables
- [ ] Test API endpoints
- [ ] Set up monitoring

### Frontend Deployment
- [ ] Deploy to Vercel/Railway
- [ ] Configure API URL
- [ ] Test dashboard functionality
- [ ] Verify responsive design

### Post-Deployment
- [ ] Test end-to-end functionality
- [ ] Monitor logs and performance
- [ ] Set up alerts for errors
- [ ] Configure backup strategy

## 🎯 Recommended Deployment Stack

### For Small Projects (Free Tier)
- **Backend**: Railway (Free tier)
- **Frontend**: Vercel (Free tier)
- **Database**: SQLite (Railway persistent volume)

### For Production
- **Backend**: Railway Pro ($5/month)
- **Frontend**: Vercel Pro ($20/month)
- **Database**: Railway PostgreSQL ($5/month)
- **Monitoring**: Railway metrics + custom logging

### For Enterprise
- **Backend**: AWS ECS/Fargate
- **Frontend**: AWS CloudFront + S3
- **Database**: AWS RDS PostgreSQL
- **Monitoring**: AWS CloudWatch + custom dashboards

## 🔗 Domain & SSL

### Custom Domain
1. **Buy domain** (Namecheap, GoDaddy, etc.)
2. **Configure DNS** to point to your deployment
3. **Enable SSL** (automatic with Vercel/Railway)

### Environment Variables Update
```bash
# Update frontend environment
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
```

Your honeypot dashboard is now ready for production deployment! 🚀
