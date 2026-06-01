import requests
import urllib3

urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)

# --------------------------------
# Catalyst Center Credentials
# --------------------------------
CATALYST_IP = input("Enter Catalyst Center IP: ")
USERNAME = input("Enter Username: ")
PASSWORD = input("Enter Password: ")
# --------------------------------
# Authenticate
# --------------------------------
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
    "X-Auth-Token": token,
    "Content-Type": "application/json"
}

print("\nConnected to Catalyst Center!")
print("=" * 70)

# --------------------------------
# Get Devices
# --------------------------------
device_url = (
    f"https://{CATALYST_IP}"
    "/dna/intent/api/v1/network-device"
)

device_response = requests.get(
    device_url,
    headers=headers,
    verify=False
)

devices = device_response.json()["response"]

# --------------------------------
# Get Interface Info
# --------------------------------
for device in devices:

    hostname = device.get("hostname")
    device_id = device.get("id")

    print(f"\nSwitch: {hostname}")
    print("=" * 70)

    interface_url = (
        f"https://{CATALYST_IP}"
        f"/dna/intent/api/v1/interface/network-device/"
        f"{device_id}"
    )

    interface_response = requests.get(
        interface_url,
        headers=headers,
        verify=False
    )

    interfaces = interface_response.json()["response"]

    for interface in interfaces:

        port_name = interface.get("portName", "N/A")
        status = interface.get("status", "Unknown")
        speed = interface.get("speed", "N/A")

        print(
            f"{port_name:<20} "
            f"Status: {status:<10} "
            f"Speed: {speed}"
        )
