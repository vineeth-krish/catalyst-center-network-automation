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
# Step 1: Get Auth Token
# -----------------------------
auth_url = f"https://{CATALYST_IP}/dna/system/api/v1/auth/token"

auth_response = requests.post(
    auth_url,
    auth=(USERNAME, PASSWORD),
    verify=False
)

token = auth_response.json()["Token"]

print("Authentication Successful!")
print()

# -----------------------------
# Step 2: Get Device Inventory
# -----------------------------
device_url = f"https://{CATALYST_IP}/dna/intent/api/v1/network-device"

headers = {
    "X-Auth-Token": token,
    "Content-Type": "application/json"
}

device_response = requests.get(
    device_url,
    headers=headers,
    verify=False
)

devices = device_response.json()["response"]

print("=" * 70)
print("CATALYST CENTER DEVICE INVENTORY")
print("=" * 70)

for device in devices:
    hostname = device.get("hostname", "N/A")
    ip = device.get("managementIpAddress", "N/A")
    platform = device.get("platformId", "N/A")
    software = device.get("softwareVersion", "N/A")
    serial = device.get("serialNumber", "N/A")

    print(f"Hostname       : {hostname}")
    print(f"Management IP  : {ip}")
    print(f"Platform       : {platform}")
    print(f"Software Ver   : {software}")
    print(f"Serial Number  : {serial}")
    print("-" * 70)
