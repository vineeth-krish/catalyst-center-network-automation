import requests
import urllib3

# Ignore SSL warnings from sandbox
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

CATALYST_IP = input("Enter Catalyst Center IP: ")
USERNAME = input("Enter Username: ")
PASSWORD = input("Enter Password: ")

url = f"https://{CATALYST_IP}/dna/system/api/v1/auth/token"

response = requests.post(
    url,
    auth=(USERNAME, PASSWORD),
    verify=False
)

print("Status Code:", response.status_code)
print(response.json())
