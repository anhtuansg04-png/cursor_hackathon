import requests
import time
import json

API_TOKEN = "ee30b17f4fce18da7071445ef03b8e97e898801abf125c3a1aaed488a63ce553"  # Replace with your actual API key
DATASET_ID = "gd_l1viktl72bvl7bjuj0"  # LinkedIn Profile Scraper Dataset ID
PROFILE_URL = "https://www.linkedin.com/in/pham-dieu-hienn"  # Replace with your target profile URL

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}

# Step 1: Trigger the scrape
trigger_url = f"https://api.brightdata.com/datasets/v3/trigger?dataset_id={DATASET_ID}&format=json"
payload = [{"url": PROFILE_URL}]
response = requests.post(trigger_url, headers=headers, json=payload)
response.raise_for_status()
snapshot_id = response.json()["snapshot_id"]
print(f"Triggered collection. Snapshot ID: {snapshot_id}")

# Step 2: Poll for completion and get results
while True:
    status_url = f"https://api.brightdata.com/datasets/v3/snapshot/{snapshot_id}?format=json"
    status_response = requests.get(status_url, headers=headers)
    status_response.raise_for_status()
    status_data = status_response.json()
    
    # When ready, API returns the data directly (list), not a status object
    if isinstance(status_data, list):
        print("Scraped LinkedIn Profile Data:")
        for profile in status_data:
            print(profile)
        
        # Save to JSON file
        with open("linkedin_results.json", "w", encoding="utf-8") as f:
            json.dump(status_data, f, indent=2, ensure_ascii=False)
        print("\nResults saved to linkedin_results.json")
        break
    
    # Still processing - check status
    status = status_data.get("status", "unknown")
    print(f"Status: {status}")
    
    if status == "failed":
        raise Exception(f"Collection failed: {status_data}")
    
    time.sleep(5)
