# ServiceSync-ShopSense

**BLE beacon system for physical movement tracking**

Part of the ServiceSync Physical OS ecosystem - correlates digital friction with physical location to prove "The Walking Tax".

## Purpose

ServiceSync-ShopSense tracks physical movement of dealership employees using BLE beacons. It correlates physical location with digital activity to identify time lost to "The Walk" - the physical distance between Tech, Advisor, and Parts Counter.

## Key Features

- **Low Cost**: $10 beacons, $50 gateways
- **Real-Time**: Sub-second location updates
- **Correlation**: Links physical movement to digital activity
- **Heatmaps**: Visualizes "The Walk" patterns
- **Dwell Time**: Calculates time spent at each location

## Architecture

```
Employee Badge (BLE Beacon)
    ↓
Gateway (Parts Counter, Service Desk, Bay)
    ↓
Gateway API (Cassia/Minew/Kontakt)
    ↓
Webhook → n8n Intelligence Engine
    ↓
Correlation with Screen Activity
```

## Hardware

### BLE Beacons ($10 each)
- **Minew E8** or **Kontakt.io Beacon Pro**
- Attach to employee badges
- 1-year battery life
- Configurable broadcast interval

### Gateways ($50 each)
- **Cassia X1000** or **Minew G1**
- Install at key locations:
  - Parts Counter
  - Service Desk
  - Each Service Bay
  - Waiting Area

## Locations Tracked

1. **Parts Counter** - Where advisors go to check inventory
2. **Service Desk** - Where advisors work on computer
3. **Service Bays** - Where technicians work
4. **Waiting Area** - Customer interaction zone

## Metrics Generated

- **Dwell Time**: How long at each location
- **Walking Time**: Time spent in transit
- **Physical/Digital Alignment**: Screen activity vs. location
- **"Walking Tax"**: Total time lost to unnecessary movement

## Tech Stack

- **Python** - Data processing
- **BLE Beacons** - Minew/Kontakt hardware
- **Gateway API** - Cassia/Minew REST API
- **Webhooks** - n8n integration
- **Supabase** - Location data storage

## Installation

### Hardware Setup

```bash
# 1. Configure beacons (via mobile app)
# - Set UUID: ServiceSync-ShopSense
# - Set broadcast interval: 1 second
# - Attach to employee badges

# 2. Install gateways
# - Mount at Parts Counter, Service Desk, Bays
# - Connect to dealership WiFi
# - Configure API access

# 3. Test beacon detection
python test_beacon_detection.py
```

### Software Setup

```bash
# Clone this repo
git clone https://github.com/ServiceSync-AI/ServiceSync-ShopSense.git
cd ServiceSync-ShopSense

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with gateway API credentials and n8n webhook

# Run the tracker
python main.py
```

## Configuration

```env
# .env
GATEWAY_API_URL=https://your-gateway-api.com
GATEWAY_API_KEY=your-api-key
N8N_WEBHOOK_URL=https://your-n8n-instance.com/webhook/beacon-movement
SUPABASE_URL=https://your-supabase-project.supabase.co
SUPABASE_KEY=your-supabase-key

# Location definitions
PARTS_COUNTER_GATEWAY=gateway-001
SERVICE_DESK_GATEWAY=gateway-002
BAY_1_GATEWAY=gateway-003
BAY_2_GATEWAY=gateway-004
```

## Development Status

🟡 **HIGH PRIORITY** - Needed for NADA "Walking Tax" proof

### Phase 1: Hardware Procurement (This Week)
- [ ] Order 10 BLE beacons ($100)
- [ ] Order 2 gateways ($100)
- [ ] Test at home (kitchen → office)
- [ ] Configure beacon broadcast settings

### Phase 2: Shreveport Deployment (Next Week)
- [ ] Install gateways at dealership
- [ ] Distribute beacons to 2 advisors, 2 parts staff
- [ ] Collect 48 hours of movement data
- [ ] Generate "Walking Tax" metrics

### Phase 3: NADA Demo (Week 3)
- [ ] Show heatmap of physical movement
- [ ] Correlate with screen friction events
- [ ] Prove time lost to "The Walk"

## Example Output

```json
{
  "employee": "Advisor-Horn",
  "timestamp": "2026-03-05T14:30:00Z",
  "location": "Parts Counter",
  "dwell_time_seconds": 180,
  "previous_location": "Service Desk",
  "walking_time_seconds": 45,
  "screen_activity": "Parts Search - Backorder detected",
  "friction_event": true
}
```

## Related Repositories

- [ServiceSync-Intelligence-Engine](https://github.com/ServiceSync-AI/ServiceSync-Data-Pipeline) - Core data processing
- [ServiceSync-Pipe](https://github.com/ServiceSync-AI/ServiceSync-Pipe) - Screenpipe plugin
- [ServiceSync-Sidekick](https://github.com/ServiceSync-AI/ServiceSync-Sidekick) - Chrome extension
- [ServiceSync-Dashboard](https://github.com/ServiceSync-AI/ServiceSync-Dashboard) - Manager command center

## Hardware Vendors

- **Minew**: https://www.minew.com/
- **Kontakt.io**: https://kontakt.io/
- **Cassia**: https://www.cassianetworks.com/

## License

MIT

## Contact

Frazier Horn - frazier@servicesync.io
