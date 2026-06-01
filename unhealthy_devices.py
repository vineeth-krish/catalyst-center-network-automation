import requests
import urllib3

# Ignore SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# -----------------------------
# Catalyst Center Credentials
# -----------------------------
CATALYST_IP = input("Enter Catalyst Center IP: ")
USERNAME = input("Enter Username: ")
PASSWORD = input("Enter Password: ")

# -----------------------------
# Step 1: Authenticate
# -----------------------------
auth_url = f"https://{CATALYST_IP}/dna/system/api/v1/auth/token"

auth_response = requests.post(
    auth_url,
    auth=(USERNAME, PASSWORD),
    verify=False
)

token = auth_response.json()["Token"]

headers = {
    "X-Auth-Token": token,
    "Content-Type": "application/json"
}

print("\nConnected to Catalyst Center!")
print("=" * 70)

# -----------------------------
# Step 2: Get Device Inventory
# -----------------------------
device_url = f"https://{CATALYST_IP}/dna/intent/api/v1/network-device"

response = requests.get(
    device_url,
    headers=headers,
    verify=False
)

devices = response.json()["response"]

print("Checking device health...\n")

healthy_count = 0
unhealthy_count = 0

for device in devices:

    hostname = device.get("hostname", "Unknown")
    ip = device.get("managementIpAddress", "N/A")
    reachability = device.get("reachabilityStatus", "Unknown")
    platform = device.get("platformId", "Unknown")

    print(f"Device: {hostname}")
    print(f"IP Address: {ip}")
    print(f"Platform: {platform}")

    # Health Logic
    if reachability == "Reachable":
        print("Status: HEALTHY")
        healthy_count += 1
    else:
        print("Status: UNHEALTHY")
        unhealthy_count += 1

    print("-" * 70)

# -----------------------------
# Final Summary
# -----------------------------
print("\nNETWORK HEALTH SUMMARY")
print("=" * 70)
print(f"Healthy Devices   : {healthy_count}")
print(f"Unhealthy Devices : {unhealthy_count}")
print(f"Total Devices     : {len(devices)}")
