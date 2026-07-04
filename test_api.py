import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'motivehub.settings')
django.setup()

from store.views import get_parts
from django.test import RequestFactory

# Create a mock request
factory = RequestFactory()
request = factory.get('/get-parts/', {'category': 'sideMirror', 'type': 'car'})

# Call the view
response = get_parts(request)

# Parse response
import json
data = json.loads(response.content)

with open('api_response.txt', 'w', encoding='utf-8') as f:
    f.write(f"Total parts returned: {len(data['parts'])}\n\n")
    for i, p in enumerate(data['parts']):
        f.write(f"{i+1}. ID: {p['id']}, Name: {p['name']}\n")

print(f"API returned {len(data['parts'])} parts - saved to api_response.txt")
