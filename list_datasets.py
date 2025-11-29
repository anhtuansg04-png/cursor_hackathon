import requests

API_TOKEN = "ee30b17f4fce18da7071445ef03b8e97e898801abf125c3a1aaed488a63ce553"

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}

# List all available datasets
response = requests.get("https://api.brightdata.com/datasets/v3/list", headers=headers)
print(f"Status: {response.status_code}")
print(response.json())
