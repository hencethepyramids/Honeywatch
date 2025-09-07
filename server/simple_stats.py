#!/usr/bin/env python3
"""
Simple stats endpoint for testing
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, text
import json

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./honeypot.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

@app.get("/stats")
async def get_stats():
    """Get aggregated attack statistics"""
    try:
        with engine.connect() as conn:
            # Total attacks
            result = conn.execute(text("SELECT COUNT(*) FROM attacks"))
            total_attacks = result.scalar()
            
            # Unique IPs
            result = conn.execute(text("SELECT COUNT(DISTINCT ip) FROM attacks"))
            unique_ips = result.scalar()
            
            # Attacks by protocol
            result = conn.execute(text("SELECT protocol, COUNT(*) FROM attacks WHERE protocol IS NOT NULL GROUP BY protocol"))
            protocol_stats = {row[0]: row[1] for row in result}
            
            # Attacks by country
            result = conn.execute(text("SELECT country, COUNT(*) FROM attacks WHERE country IS NOT NULL AND country != 'Unknown' GROUP BY country"))
            country_stats = {row[0]: row[1] for row in result}
            
            return {
                "total_attacks": total_attacks,
                "unique_ips": unique_ips,
                "attacks_by_protocol": protocol_stats,
                "attacks_by_country": country_stats,
                "recent_attacks": []
            }
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
