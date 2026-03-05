import os
import time
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

GATEWAY_API_URL = os.getenv("GATEWAY_API_URL")
GATEWAY_API_KEY = os.getenv("GATEWAY_API_KEY")
N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL")

# Location mapping
LOCATIONS = {
    "gateway-001": "Parts Counter",
    "gateway-002": "Service Desk",
    "gateway-003": "Bay 1",
    "gateway-004": "Bay 2",
}

def get_beacon_locations():
    """Fetch current beacon locations from gateway API"""
    # TODO: Implement actual gateway API call
    # This is a placeholder for Cassia/Minew API integration
    pass

def calculate_dwell_time(employee_id, location, last_seen):
    """Calculate how long employee has been at location"""
    current_time = datetime.now()
    dwell_seconds = (current_time - last_seen).total_seconds()
    return dwell_seconds

def send_movement_event(event_data):
    """Send movement event to n8n intelligence engine"""
    try:
        response = requests.post(N8N_WEBHOOK_URL, json=event_data)
        print(f"Movement event sent: {event_data['employee']} at {event_data['location']} - Status: {response.status_code}")
    except Exception as e:
        print(f"Error sending movement event: {e}")

def main():
    print("ServiceSync-ShopSense starting...")
    print(f"Monitoring locations: {list(LOCATIONS.values())}")
    
    employee_states = {}  # Track last known location and time
    
    while True:
        # TODO: Get beacon locations from gateway API
        # TODO: Calculate dwell times
        # TODO: Detect location changes
        # TODO: Send webhook when significant movement detected
        
        time.sleep(1)  # Poll every second

if __name__ == "__main__":
    main()
