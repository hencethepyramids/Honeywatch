# 🚀 Scripts Directory

This directory contains all the shell scripts for managing your honeypot dashboard.

## 📋 Available Scripts

### 🔧 **fix-and-start.sh** (Recommended)
**Purpose**: Complete setup and startup script that fixes common issues and starts all services.

**Usage**:
```bash
./scripts/fix-and-start.sh
```

**What it does**:
- ✅ Kills existing processes and frees up ports
- ✅ Starts backend API (port 8000)
- ✅ Starts stats API (port 8001)
- ✅ Starts frontend (port 3000)
- ✅ Tests all services
- ✅ Saves logs to `logs/` directory

### 🎯 **start-everything.sh**
**Purpose**: Simple startup script for when everything is already working.

**Usage**:
```bash
./scripts/start-everything.sh
```

**What it does**:
- Starts all services in the background
- Tests service connectivity
- Shows service URLs

### 🏠 **start-local.sh**
**Purpose**: Local development startup with port conflict handling.

**Usage**:
```bash
./scripts/start-local.sh
```

**What it does**:
- Handles port conflicts
- Starts services for local development
- Includes error handling

### 🚀 **deploy.sh**
**Purpose**: Deployment script for cloud platforms (Railway, Render, etc.).

**Usage**:
```bash
./scripts/deploy.sh
```

**What it does**:
- Deploys backend to Railway
- Sets up environment variables
- Configures production settings

### ⚡ **start.sh**
**Purpose**: Basic startup script (legacy).

**Usage**:
```bash
./scripts/start.sh
```

## 🎯 **Quick Start**

For most users, use the fix-and-start script:

```bash
./scripts/fix-and-start.sh
```

This will handle everything and get your dashboard running at http://localhost:3000

## 📝 **Logs**

All service logs are saved in the `logs/` directory:
- `logs/backend.log` - Backend API logs
- `logs/stats.log` - Stats API logs  
- `logs/frontend.log` - Frontend logs

## 🧪 **Testing**

After starting services, generate test data:
```bash
python test_data.py
```

## 🛠️ **Troubleshooting**

If services won't start:
1. Run `./scripts/fix-and-start.sh` (handles most issues)
2. Check logs in `logs/` directory
3. Ensure ports 8000, 8001, 3000 are free
4. Verify Python virtual environment is activated

## 📱 **Access URLs**

- **Dashboard**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Stats API**: http://localhost:8001
