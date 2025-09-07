from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Text
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from pydantic import BaseModel
from datetime import datetime, timedelta
import geoip2.database
import geoip2.errors
import os
from typing import List, Optional
import json

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./honeypot.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False},
    pool_pre_ping=True,
    pool_recycle=300
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database models
class Attack(Base):
    __tablename__ = "attacks"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    ip = Column(String, index=True)
    protocol = Column(String)
    attack_type = Column(String)
    username = Column(String, nullable=True)
    password = Column(String, nullable=True)
    country = Column(String, nullable=True)
    city = Column(String, nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    raw_log = Column(Text, nullable=True)

# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic models
class LogEntry(BaseModel):
    timestamp: Optional[str] = None
    ip: str
    protocol: str
    attack_type: str
    username: Optional[str] = None
    password: Optional[str] = None
    raw_log: Optional[str] = None

class AttackResponse(BaseModel):
    id: int
    timestamp: datetime
    ip: str
    protocol: str
    attack_type: str
    username: Optional[str]
    country: Optional[str]
    city: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]

class StatsResponse(BaseModel):
    total_attacks: int
    unique_ips: int
    attacks_by_protocol: dict
    attacks_by_country: dict
    recent_attacks: List[AttackResponse]

# FastAPI app
app = FastAPI(title="Honeypot Dashboard API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# GeoIP database (you'll need to download this separately)
GEOIP_DB_PATH = "GeoLite2-City.mmdb"

def get_geo_info(ip: str) -> dict:
    """Get geographical information for an IP address"""
    try:
        if os.path.exists(GEOIP_DB_PATH):
            with geoip2.database.Reader(GEOIP_DB_PATH) as reader:
                response = reader.city(ip)
                return {
                    "country": response.country.name,
                    "city": response.city.name,
                    "latitude": response.location.latitude,
                    "longitude": response.location.longitude
                }
    except (geoip2.errors.AddressNotFoundError, geoip2.errors.GeoIP2Error):
        pass
    except Exception as e:
        print(f"GeoIP error: {e}")
    
    # Mock coordinates for testing - using hash of IP for consistent placement
    import hashlib
    ip_hash = int(hashlib.md5(ip.encode()).hexdigest()[:8], 16)
    # Generate coordinates in different regions
    regions = [
        (40.7128, -74.0060, "New York, USA"),  # North America
        (51.5074, -0.1278, "London, UK"),      # Europe
        (35.6762, 139.6503, "Tokyo, Japan"),   # Asia
        (-33.8688, 151.2093, "Sydney, Australia"), # Oceania
        (-22.9068, -43.1729, "Rio de Janeiro, Brazil"), # South America
        (55.7558, 37.6176, "Moscow, Russia"),  # Eastern Europe
        (28.6139, 77.2090, "New Delhi, India"), # South Asia
        (-26.2041, 28.0473, "Johannesburg, South Africa"), # Africa
    ]
    region_idx = ip_hash % len(regions)
    latitude, longitude, location = regions[region_idx]
    country = location.split(", ")[1]
    city = location.split(", ")[0]
    
    return {
        "country": country,
        "city": city,
        "latitude": latitude,
        "longitude": longitude
    }

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/logs")
async def receive_logs(log_entry: LogEntry):
    """Receive new attack logs from honeypot"""
    db = next(get_db())
    
    # Parse timestamp if provided
    timestamp = datetime.utcnow()
    if log_entry.timestamp:
        try:
            timestamp = datetime.fromisoformat(log_entry.timestamp.replace('Z', '+00:00'))
        except:
            pass
    
    # Get geographical information
    geo_info = get_geo_info(log_entry.ip)
    
    # Create attack record
    attack = Attack(
        timestamp=timestamp,
        ip=log_entry.ip,
        protocol=log_entry.protocol,
        attack_type=log_entry.attack_type,
        username=log_entry.username,
        password=log_entry.password,
        country=geo_info["country"],
        city=geo_info["city"],
        latitude=geo_info["latitude"],
        longitude=geo_info["longitude"],
        raw_log=log_entry.raw_log
    )
    
    db.add(attack)
    db.commit()
    db.refresh(attack)
    
    return {"message": "Log received successfully", "attack_id": attack.id}

@app.get("/attacks", response_model=List[AttackResponse])
async def get_attacks(limit: int = 50, offset: int = 0):
    """Get recent attack attempts"""
    db = next(get_db())
    attacks = db.query(Attack).order_by(Attack.timestamp.desc()).offset(offset).limit(limit).all()
    return attacks

@app.get("/stats")
async def get_stats():
    """Get aggregated attack statistics"""
    try:
        db = next(get_db())
        
        # Total attacks
        total_attacks = db.query(Attack).count()
        
        # Unique IPs
        unique_ips = db.query(Attack.ip).distinct().count()
        
        # Simple protocol stats
        protocol_stats = {}
        if total_attacks > 0:
            # Get all attacks and count protocols manually
            all_attacks = db.query(Attack).all()
            for attack in all_attacks:
                if attack.protocol:
                    protocol_stats[attack.protocol] = protocol_stats.get(attack.protocol, 0) + 1
        
        # Simple country stats
        country_stats = {}
        if total_attacks > 0:
            all_attacks = db.query(Attack).all()
            for attack in all_attacks:
                if attack.country and attack.country != "Unknown":
                    country_stats[attack.country] = country_stats.get(attack.country, 0) + 1
        
        # Recent attacks (last 10)
        recent_attacks = db.query(Attack).order_by(Attack.timestamp.desc()).limit(10).all()
        
        return {
            "total_attacks": total_attacks,
            "unique_ips": unique_ips,
            "attacks_by_protocol": protocol_stats,
            "attacks_by_country": country_stats,
            "recent_attacks": recent_attacks
        }
    except Exception as e:
        print(f"Error in get_stats: {e}")
        return {"error": str(e)}

@app.get("/attacks/time-series")
async def get_time_series(hours: int = 24):
    """Get attack data for time series visualization"""
    db = next(get_db())
    since = datetime.utcnow() - timedelta(hours=hours)
    
    # Group attacks by hour
    attacks = db.query(Attack).filter(Attack.timestamp >= since).all()
    
    # Create hourly buckets
    time_series = {}
    for attack in attacks:
        hour_key = attack.timestamp.replace(minute=0, second=0, microsecond=0)
        if hour_key not in time_series:
            time_series[hour_key] = 0
        time_series[hour_key] += 1
    
    return [{"timestamp": str(k), "count": v} for k, v in sorted(time_series.items())]

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.utcnow()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
