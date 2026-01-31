from model import compare_images
import requests
import requests
import json

match_score = 0
is_match = 1
webhook_url = "https://nandha007.app.n8n.cloud/webhook-test/40bd70e2-d9f5-42c7-a067-9ab2557008f3" # Paste the URL from Step 1



score = compare_images("lost.jpeg", "found0.jpeg")
print("\n\nThis is lost image vs found0 image")
print(score)
if(score>=0.85):
    is_match=1
    match_score = int(score*100)
else:
    is_match=0

payload = {
    "match_percentage": match_score,
    "match_status": is_match,
    "lost_person": {
        "name": "Nanda Kishor",
        "email": "praanesh27@gmail.com",
        "phone": "+919876543210"
    },
    "finder": {
        "name": "Rahul S.",
        "email": "praneshsivashankar@gmail.com",
        "phone": "+919988776655"
    }
}

if is_match == 1:
    try:
        response = requests.post(webhook_url, json=payload)
        if response.status_code == 200:
            print("Successfully sent to n8n!")
        else:
            print(f"Failed to send: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
