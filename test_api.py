import requests
import json

def test_api():
    base_url = "http://127.0.0.1:5000"

    print("Testing API endpoints...")
    print("=" * 60)

    # Test 1: Get Ahmedabad places
    print("\n1. Testing /api/places/Ahmedabad")
    try:
        response = requests.get(f"{base_url}/api/places/Ahmedabad")
        data = response.json()
        print(f"   Status: {response.status_code}")
        print(f"   Places count: {len(data.get('places', []))}")
        print(f"   Hotels count: {len(data.get('hotels', []))}")
        print(f"   Food count: {len(data.get('food', []))}")
        if data.get('places'):
            print(f"   Sample place: {data['places'][0]['name']}")
    except Exception as e:
        print(f"   Error: {e}")

    # Test 2: Search for other districts
    print("\n2. Testing /api/places/Amreli")
    try:
        response = requests.get(f"{base_url}/api/places/Amreli")
        data = response.json()
        print(f"   Status: {response.status_code}")
        print(f"   Places count: {len(data.get('places', []))}")
        if data.get('places'):
            print(f"   Sample place: {data['places'][0]['name']}")
    except Exception as e:
        print(f"   Error: {e}")

    # Test 3: Search query
    print("\n3. Testing /api/search?query=Ahmedabad")
    try:
        response = requests.get(f"{base_url}/api/search?query=Ahmedabad")
        data = response.json()
        print(f"   Status: {response.status_code}")
        print(f"   Results count: {len(data)}")
        if data:
            print(f"   Sample result: {data[0]['name']}")
    except Exception as e:
        print(f"   Error: {e}")

    # Test 4: Search for other district
    print("\n4. Testing /api/search?query=Bharuch")
    try:
        response = requests.get(f"{base_url}/api/search?query=Bharuch")
        data = response.json()
        print(f"   Status: {response.status_code}")
        print(f"   Results count: {len(data)}")
        if data:
            print(f"   Sample result: {data[0]['name']}")
    except Exception as e:
        print(f"   Error: {e}")

    print("\n" + "=" * 60)
    print("API testing completed!")

if __name__ == '__main__':
    test_api()
