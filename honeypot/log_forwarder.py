#!/usr/bin/env python3
"""
Log forwarder for Cowrie honeypot
Reads JSON logs from Cowrie and forwards them to the dashboard API
"""

import json
import os
import time
import requests
from datetime import datetime
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_URL = os.getenv('API_URL', 'http://localhost:8000/logs')
LOG_DIR = '/var/log/cowrie'
LOG_FILE = 'cowrie.json'

def parse_cowrie_log(log_line):
    """Parse a Cowrie JSON log line and extract relevant information"""
    try:
        data = json.loads(log_line.strip())
        
        # Extract basic information
        timestamp = data.get('timestamp', datetime.utcnow().isoformat())
        src_ip = data.get('src_ip', 'unknown')
        event_id = data.get('eventid', '')
        
        # Determine protocol and attack type based on event
        protocol = 'unknown'
        attack_type = 'unknown'
        username = None
        password = None
        
        if event_id == 'cowrie.login.success' or event_id == 'cowrie.login.failed':
            protocol = 'ssh'
            attack_type = 'login_attempt'
            username = data.get('username')
            password = data.get('password')
        elif event_id == 'cowrie.command.input':
            protocol = 'ssh'
            attack_type = 'command_execution'
        elif event_id == 'cowrie.session.connect':
            protocol = 'ssh'
            attack_type = 'connection'
        elif event_id == 'cowrie.session.file_download':
            protocol = 'ssh'
            attack_type = 'file_download'
        elif 'telnet' in event_id:
            protocol = 'telnet'
            attack_type = 'login_attempt'
            username = data.get('username')
            password = data.get('password')
        
        return {
            'timestamp': timestamp,
            'ip': src_ip,
            'protocol': protocol,
            'attack_type': attack_type,
            'username': username,
            'password': password,
            'raw_log': log_line.strip()
        }
    except Exception as e:
        logger.error(f"Error parsing log line: {e}")
        return None

def forward_log(log_data):
    """Forward parsed log data to the API"""
    try:
        response = requests.post(API_URL, json=log_data, timeout=10)
        if response.status_code == 200:
            logger.info(f"Successfully forwarded log for IP {log_data['ip']}")
        else:
            logger.error(f"API returned status {response.status_code}: {response.text}")
    except Exception as e:
        logger.error(f"Error forwarding log: {e}")

def monitor_logs():
    """Monitor the Cowrie log file for new entries"""
    log_path = Path(LOG_DIR) / LOG_FILE
    
    if not log_path.exists():
        logger.warning(f"Log file {log_path} does not exist. Waiting...")
        return
    
    logger.info(f"Monitoring log file: {log_path}")
    
    # Read from the end of the file
    with open(log_path, 'r') as f:
        f.seek(0, 2)  # Go to end of file
        
        while True:
            line = f.readline()
            if line:
                log_data = parse_cowrie_log(line)
                if log_data:
                    forward_log(log_data)
            else:
                time.sleep(1)  # Wait for new log entries

def main():
    """Main function"""
    logger.info(f"Starting log forwarder for API: {API_URL}")
    
    # Wait for log file to exist
    log_path = Path(LOG_DIR) / LOG_FILE
    while not log_path.exists():
        logger.info("Waiting for Cowrie log file to be created...")
        time.sleep(5)
    
    # Start monitoring
    try:
        monitor_logs()
    except KeyboardInterrupt:
        logger.info("Log forwarder stopped by user")
    except Exception as e:
        logger.error(f"Unexpected error: {e}")

if __name__ == '__main__':
    main()
