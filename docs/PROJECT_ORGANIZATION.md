# 📁 Project Organization

## 🎯 **Overview**

The honeypot dashboard project is now fully organized with a clean, logical structure that separates different types of files and makes the project easy to navigate and maintain.

## 📂 **Directory Structure**

```
honeypot-dashboard/
├── 📁 client/              # Next.js frontend application
│   ├── src/
│   ├── package.json
│   └── ...
├── 📁 server/              # FastAPI backend application
│   ├── main.py
│   ├── simple_stats.py
│   ├── requirements.txt
│   ├── venv/
│   └── honeypot.db
├── 📁 honeypot/            # Cowrie honeypot setup
│   ├── docker-compose.yml
│   ├── Dockerfile
│   ├── log_forwarder.py
│   └── cowrie.cfg
├── 📁 docs/                # All documentation
│   ├── README.md
│   ├── CONSOLE_ERRORS_FIXED.md
│   ├── DEPLOYMENT_GUIDE.md
│   ├── HYDRATION_FIX.md
│   ├── MAP_AND_UI_FIXES.md
│   ├── PROJECT_ORGANIZATION.md
│   ├── QUICK_START.md
│   ├── SETUP_COMPLETE.md
│   ├── TESTING_GUIDE.md
│   └── USAGE_GUIDE.md
├── 📁 scripts/             # All shell scripts
│   ├── README.md
│   ├── deploy.sh
│   ├── fix-and-start.sh
│   ├── start-everything.sh
│   ├── start-local.sh
│   └── start.sh
├── 📁 logs/                # All service logs
│   ├── README.md
│   ├── backend.log
│   ├── frontend.log
│   └── stats.log
├── 📄 README.md            # Main project documentation
└── 📄 test_data.py         # Test data generator
```

## 📋 **Directory Purposes**

### 🎨 **client/**
- **Purpose**: Next.js React frontend application
- **Contains**: React components, pages, styles, configuration
- **Key Files**: `src/app/page.tsx`, `package.json`, `tailwind.config.js`

### 🔧 **server/**
- **Purpose**: FastAPI Python backend application
- **Contains**: API endpoints, database models, business logic
- **Key Files**: `main.py`, `simple_stats.py`, `requirements.txt`, `honeypot.db`

### 🍯 **honeypot/**
- **Purpose**: Cowrie honeypot setup and configuration
- **Contains**: Docker configuration, log forwarding, honeypot config
- **Key Files**: `docker-compose.yml`, `log_forwarder.py`, `cowrie.cfg`

### 📚 **docs/**
- **Purpose**: All project documentation and guides
- **Contains**: Setup guides, troubleshooting, deployment instructions
- **Key Files**: `TESTING_GUIDE.md`, `DEPLOYMENT_GUIDE.md`, `USAGE_GUIDE.md`

### 🚀 **scripts/**
- **Purpose**: All shell scripts for project management
- **Contains**: Startup scripts, deployment scripts, utility scripts
- **Key Files**: `fix-and-start.sh`, `deploy.sh`, `start-everything.sh`

### 📝 **logs/**
- **Purpose**: All service log files
- **Contains**: Backend logs, frontend logs, stats API logs
- **Key Files**: `backend.log`, `frontend.log`, `stats.log`

## 🎯 **Benefits of This Organization**

### ✅ **Clean Root Directory**
- Only essential files in root: `README.md`, `test_data.py`
- No clutter from logs, scripts, or documentation

### ✅ **Logical Grouping**
- Related files are grouped together
- Easy to find what you're looking for
- Clear separation of concerns

### ✅ **Easy Maintenance**
- Scripts are centralized and documented
- Logs are organized and easy to monitor
- Documentation is comprehensive and accessible

### ✅ **Scalability**
- Easy to add new scripts to `scripts/`
- Easy to add new documentation to `docs/`
- Easy to add new log files to `logs/`

## 🚀 **Quick Commands**

### **Start Everything**
```bash
./scripts/fix-and-start.sh
```

### **View Logs**
```bash
tail -f logs/backend.log
tail -f logs/frontend.log
tail -f logs/stats.log
```

### **Access Documentation**
```bash
# View all docs
ls docs/

# Read specific guide
cat docs/TESTING_GUIDE.md
```

### **Generate Test Data**
```bash
python test_data.py
```

## 📊 **File Count Summary**

- **📁 docs/**: 9 documentation files
- **📁 scripts/**: 5 shell scripts + README
- **📁 logs/**: 3 log files + README
- **📁 client/**: Next.js application files
- **📁 server/**: FastAPI application files
- **📁 honeypot/**: Docker and honeypot files

## 🎉 **Result**

Your honeypot dashboard project is now:
- ✅ **Well-organized** with logical directory structure
- ✅ **Easy to navigate** with clear file locations
- ✅ **Maintainable** with separated concerns
- ✅ **Documented** with comprehensive guides
- ✅ **Professional** with clean project structure

The project is ready for development, deployment, and collaboration! 🛡️✨
