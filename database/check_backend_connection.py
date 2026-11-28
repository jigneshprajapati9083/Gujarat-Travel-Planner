import requests
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 80)
print("TESTING BACKEND API CONNECTION")
print("=" * 80)

try:
    response = requests.get("http://localhost:5000/api/places/Gandhinagar", timeout=5)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response OK: {response.ok}")

    if response.ok:
        data = response.json()
        print(f"\nPlaces count: {len(data.get('places', []))}")
        print(f"Hotels count: {len(data.get('hotels', []))}")
        print(f"Food count: {len(data.get('food', []))}")

        print("\nFirst 10 places from API:")
        for i, place in enumerate(data.get('places', [])[:10], 1):
            print(f"{i}. {place['name']} | city: {place['city']}")
    else:
        print(f"Error response: {response.text}")

except requests.exceptions.ConnectionError:
    print("\nERROR: Cannot connect to backend at http://localhost:5000")
    print("Backend is not running!")
except Exception as e:
    print(f"\nERROR: {e}")
