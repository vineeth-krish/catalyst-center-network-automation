# Cisco Catalyst Center Network Automation

Network automation project using Cisco Catalyst Center APIs and Python.

## Features

- Authentication Token Generation
- Network Device Inventory
- Unhealthy Device Detection
- Switch Port Monitoring
- Inventory CSV Export

## Technologies Used

- Python
- Cisco Catalyst Center API
- REST APIs
- Cisco DevNet Sandbox
- Requests Library

## Project Structure

```bash
auth.py                 # Generate API token
get_devices.py          # Fetch network inventory
unhealthy_devices.py    # Detect unhealthy devices
switch_ports.py         # Monitor switch ports
inventory_report.py     # Export inventory to CSV
```

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Run example:

```bash
python get_devices.py
```

## Skills Demonstrated

- Network Automation
- REST API Integration
- Python Scripting
- Device Monitoring
- NetDevOps Concepts
## Screenshots

### Device Inventory

![Device Inventory](screenshots/device_inventory.png)

### Switch Port Monitoring

![Switch Ports](screenshots/switch_ports.png)
