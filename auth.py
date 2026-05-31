import requests
import urllib3

# Ignore SSL warnings from sandbox
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

CATALYST_IP = "10.10.20.185"
USERNAME = "administrator"
PASSWORD = "Cisco1234!"

url = f"https://{CATALYST_IP}/dna/system/api/v1/auth/token"

response = requests.post(
    url,
    auth=(USERNAME, PASSWORD),
    verify=False
)

print("Status Code:", response.status_code)
print(response.json())
