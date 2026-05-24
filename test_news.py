"""Quick test script for news API."""
import os
import sys

# Setup Django
sys.path.insert(0, 'd:/ajps_py313_fixed/admission_job_predictor')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()

from django.test import Client

client = Client()

# Test the news API
print("Testing /news/api/?category=job_market...")
response = client.get('/news/api/?category=job_market')
print(f"Status: {response.status_code}")
print(f"Content-Type: {response.get('Content-Type')}")

if response.status_code == 200:
    import json
    try:
        data = json.loads(response.content)
        print(f"Articles count: {data.get('count', 0)}")
        if data.get('articles'):
            print(f"First article: {data['articles'][0].get('title', 'N/A')[:60]}")
            print("SUCCESS: News feature is working!")
        else:
            print("WARNING: No articles returned (RSS feeds may be down)")
    except json.JSONDecodeError:
        print("ERROR: Response is not JSON")
        print(response.content[:500])
elif response.status_code == 302:
    print("Redirected to login - authentication required")
    print("This is expected for unauthenticated access")
else:
    print(f"Error: {response.content[:200]}")
