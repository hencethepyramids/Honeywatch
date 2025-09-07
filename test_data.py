#!/usr/bin/env python3
"""
Test script to generate sample attack data for the honeypot dashboard
"""

import requests
import json
import random
import time
from datetime import datetime, timedelta

API_URL = "http://localhost:8000/logs"

# Sample data for generating realistic attack logs
COUNTRIES = [
    "China", "Russia", "United States", "Brazil", "India", 
    "Germany", "France", "United Kingdom", "Japan", "South Korea",
    "Italy", "Spain", "Canada", "Australia", "Netherlands"
]

CITIES = {
    "China": ["Beijing", "Shanghai", "Guangzhou", "Shenzhen"],
    "Russia": ["Moscow", "Saint Petersburg", "Novosibirsk", "Yekaterinburg"],
    "United States": ["New York", "Los Angeles", "Chicago", "Houston"],
    "Brazil": ["São Paulo", "Rio de Janeiro", "Brasília", "Salvador"],
    "India": ["Mumbai", "Delhi", "Bangalore", "Chennai"],
    "Germany": ["Berlin", "Munich", "Hamburg", "Frankfurt"],
    "France": ["Paris", "Lyon", "Marseille", "Toulouse"],
    "United Kingdom": ["London", "Manchester", "Birmingham", "Glasgow"],
    "Japan": ["Tokyo", "Osaka", "Kyoto", "Yokohama"],
    "South Korea": ["Seoul", "Busan", "Incheon", "Daegu"]
}

PROTOCOLS = ["ssh", "telnet", "http", "ftp"]
ATTACK_TYPES = ["login_attempt", "brute_force", "scan", "exploit"]
USERNAMES = ["admin", "root", "user", "test", "guest", "administrator"]
PASSWORDS = ["123456", "password", "admin", "root", "test", "12345"]

def generate_ip():
    """Generate a random IP address"""
    return f"{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}"

def generate_attack_log():
    """Generate a sample attack log entry"""
    country = random.choice(COUNTRIES)
    city = random.choice(CITIES.get(country, ["Unknown"]))
    protocol = random.choice(PROTOCOLS)
    attack_type = random.choice(ATTACK_TYPES)
    
    # Generate timestamp within the last 24 hours
    timestamp = datetime.utcnow() - timedelta(
        hours=random.randint(0, 24),
        minutes=random.randint(0, 59),
        seconds=random.randint(0, 59)
    )
    
    log_entry = {
        "timestamp": timestamp.isoformat() + "Z",
        "ip": generate_ip(),
        "protocol": protocol,
        "attack_type": attack_type,
        "username": random.choice(USERNAMES) if attack_type in ["login_attempt", "brute_force"] else None,
        "password": random.choice(PASSWORDS) if attack_type in ["login_attempt", "brute_force"] else None,
        "raw_log": json.dumps({
            "timestamp": timestamp.isoformat(),
            "src_ip": generate_ip(),
            "eventid": f"cowrie.{attack_type}",
            "username": random.choice(USERNAMES) if attack_type in ["login_attempt", "brute_force"] else None,
            "password": random.choice(PASSWORDS) if attack_type in ["login_attempt", "brute_force"] else None
        })
    }
    
    return log_entry

def send_attack_log(log_entry):
    """Send attack log to the API"""
    try:
        response = requests.post(API_URL, json=log_entry, timeout=10)
        if response.status_code == 200:
            print(f"✅ Sent attack from {log_entry['ip']} ({log_entry['protocol']})")
            return True
        else:
            print(f"❌ Failed to send log: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error sending log: {e}")
        return False

def main():
    """Main function to generate test data"""
    print("🧪 Generating test attack data...")
    print(f"📡 Sending to API: {API_URL}")
    print("Press Ctrl+C to stop")
    print()
    
    count = 0
    try:
        while True:
            log_entry = generate_attack_log()
            if send_attack_log(log_entry):
                count += 1
                if count % 10 == 0:
                    print(f"📊 Generated {count} attack logs")
            
            # Wait between 1-5 seconds
            time.sleep(random.uniform(1, 5))
            
    except KeyboardInterrupt:
        print(f"\n✅ Generated {count} attack logs total")
        print("🛑 Stopping test data generation")

if __name__ == "__main__":
    main()
