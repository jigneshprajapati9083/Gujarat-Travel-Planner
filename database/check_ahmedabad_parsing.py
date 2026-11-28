import sys
import io
sys.path.insert(0, r'C:\Users\Jignesh Prajapati\Desktop\New folder\travel_planner\database')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from import_gujarat_data import parse_gujarat_data

json_file = r'C:\Users\Jignesh Prajapati\Desktop\New folder\travel_planner\gujarat_travel_source_data.json'

print("=" * 80)
print("CHECKING AHMEDABAD PARSING")
print("=" * 80)

parsed_data = parse_gujarat_data(json_file)

# Check all places with Ahmedabad in city name
ahmedabad_cities = set()
for place in parsed_data['places']:
    if 'ahmedabad' in place['city'].lower():
        ahmedabad_cities.add(place['city'])

print(f"\nCity names containing 'Ahmedabad':")
for city in sorted(ahmedabad_cities):
    count = len([p for p in parsed_data['places'] if p['city'] == city])
    print(f"  {city}: {count} places")

# Show samples from each
print("\n" + "=" * 80)
print("SAMPLE PLACES BY CITY NAME")
print("=" * 80)
for city in sorted(ahmedabad_cities):
    places = [p for p in parsed_data['places'] if p['city'] == city]
    print(f"\n{city} ({len(places)} places):")
    for i, place in enumerate(places[:5], 1):
        print(f"  {i}. {place['name']}")
