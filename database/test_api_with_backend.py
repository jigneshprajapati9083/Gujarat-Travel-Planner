import requests
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 80)
print("TESTING API ENDPOINTS WITH BACKEND")
print("=" * 80)

base_url = "http://localhost:5000"

# Test Gandhinagar
print("\nTesting /api/places/Gandhinagar")
try:
    response = requests.get(f"{base_url}/api/places/Gandhinagar", timeout=3)
    if response.ok:
        data = response.json()
        print(f"Status: {response.status_code}")
        print(f"Places count: {len(data.get('places', []))}")
        print(f"Hotels count: {len(data.get('hotels', []))}")
        print(f"Food count: {len(data.get('food', []))}")
        print("\nFirst 5 places:")
        for i, place in enumerate(data.get('places', [])[:5], 1):
            print(f"  {i}. {place['name']} | city: {place['city']}")
    else:
        print(f"Error: {response.status_code} - {response.text}")
except requests.exceptions.ConnectionError:
    print("ERROR: Backend not running at http://localhost:5000")
    print("You need to start the backend server first")
except Exception as e:
    print(f"ERROR: {e}")

# Test Ahmedabad
print("\n" + "=" * 80)
print("Testing /api/places/Ahmedabad")
try:
    response = requests.get(f"{base_url}/api/places/Ahmedabad", timeout=3)
    if response.ok:
        data = response.json()
        print(f"Status: {response.status_code}")
        print(f"Places count: {len(data.get('places', []))}")
        print("\nFirst 5 places:")
        for i, place in enumerate(data.get('places', [])[:5], 1):
            print(f"  {i}. {place['name']} | city: {place['city']}")
    else:
        print(f"Error: {response.status_code}")
except requests.exceptions.ConnectionError:
    print("ERROR: Backend not running")
except Exception as e:
    print(f"ERROR: {e}")
