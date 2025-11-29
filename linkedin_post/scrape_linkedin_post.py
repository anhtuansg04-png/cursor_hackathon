import requests
import time
import json

API_TOKEN = "ee30b17f4fce18da7071445ef03b8e97e898801abf125c3a1aaed488a63ce553"
# TODO: Replace with your LinkedIn Posts dataset ID from Bright Data dashboard
# Go to: https://brightdata.com/cp/datasets -> Find "LinkedIn Posts" -> Copy dataset ID
DATASET_ID = "gd_l7q7dkp21limvmx1f"  # LinkedIn Posts Dataset ID

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}


def scrape_linkedin_posts(post_urls: list[str]) -> list:
    """
    Scrape LinkedIn posts by URL.
    
    Args:
        post_urls: List of LinkedIn post URLs to scrape
        
    Returns:
        List of scraped post data
    """
    # Step 1: Trigger the scrape
    trigger_url = f"https://api.brightdata.com/datasets/v3/trigger?dataset_id={DATASET_ID}&format=json"
    payload = [{"url": url} for url in post_urls]
    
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

        # When ready, API returns the data directly (list)
        if isinstance(status_data, list):
            print("Scraped LinkedIn Post Data:")
            for post in status_data:
                print(post)

            # Save to JSON file
            with open("linkedin_posts_results.json", "w", encoding="utf-8") as f:
                json.dump(status_data, f, indent=2, ensure_ascii=False)
            print("\nResults saved to linkedin_posts_results.json")
            return status_data

        # Still processing - check status
        status = status_data.get("status", "unknown")
        print(f"Status: {status}")

        if status == "failed":
            raise Exception(f"Collection failed: {status_data}")

        time.sleep(5)


if __name__ == "__main__":
    # Enter LinkedIn post URLs here
    post_urls = [
        input("Enter LinkedIn post URL: ")
    ]
    
    scrape_linkedin_posts(post_urls)
