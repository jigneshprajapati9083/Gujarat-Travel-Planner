import requests
import json

def test_gandhinagar():
    base_url = "http://127.0.0.1:5000"

    print("Testing Gandhinagar API response...")
    print("=" * 60)

    response = requests.get(f"{base_url}/api/places/Gandhinagar")
    data = response.json()

    print(f"\nStatus: {response.status_code}")
    print(f"Places count: {len(data.get('places', []))}")
    print(f"Hotels count: {len(data.get('hotels', []))}")
    print(f"Food count: {len(data.get('food', []))}")

    print("\nFirst 10 places returned:")
    for i, place in enumerate(data.get('places', [])[:10], 1):
        print(f"{i}. {place['name']} | city: {place['city']} | category: {place['category']}")

    print("\nFirst 5 hotels returned:")
    for i, hotel in enumerate(data.get('hotels', [])[:5], 1):
        print(f"{i}. {hotel['name']} | city: {hotel['city']}")

if __name__ == '__main__':
    test_gandhinagar()
