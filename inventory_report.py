import requests
import urllib3
import csv

urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)

# -----------------------------
# Credentials
# -----------------------------
CATALYST_IP = input("Enter Catalyst Center IP: ")
USERNAME = input("Enter Username: ")
PASSWORD = input("Enter Password: ")

# -----------------------------
# Authentication
# -----------------------------
auth_url = (
    f"https://{CATALYST_IP}"
    "/dna/system/api/v1/auth/token"
)

auth_response = requests.post(
    auth_url,
    auth=(USERNAME, PASSWORD),
    verify=False
)

token = auth_response.json()["Token"]

headers = {
    "X-Auth-Token": token
}

# -----------------------------
# Get Device Inventory
# -----------------------------
device_url = (
    f"https://{CATALYST_IP}"
    "/dna/intent/api/v1/network-device"
)

response = requests.get(
    device_url,
    headers=headers,
    verify=False
)

devices = response.json()["response"]

# -----------------------------
# Create CSV Report
# -----------------------------
filename = "network_inventory.csv"

with open(
    filename,
    mode="w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Hostname",
        "Management IP",
        "Platform",
        "Software Version",
        "Reachability",
        "Serial Number"
    ])

    for device in devices:

        writer.writerow([
            device.get("hostname"),
            device.get("managementIpAddress"),
            device.get("platformId"),
            device.get("softwareVersion"),
            device.get("reachabilityStatus"),
            device.get("serialNumber")
        ])

print(
    f"\nInventory exported "
    f"to {filename}"
)
