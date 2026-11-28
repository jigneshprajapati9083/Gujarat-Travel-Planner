import sys
import io
import os

sys.path.insert(0, os.path.dirname(__file__))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from import_gujarat_data import parse_gujarat_data

json_file = os.path.join(os.path.dirname(__file__), '..', 'gujarat_travel_source_data.json')

print("=" * 80)
print("TESTING IMPROVED PARSER")
print("=" * 80)

print("\nParsing JSON file...")
parsed_data = parse_gujarat_data(json_file)

print(f"\nTotal places parsed: {len(parsed_data['places'])}")
print(f"Total hotels parsed: {len(parsed_data['hotels'])}")
print(f"Total food items parsed: {len(parsed_data['food'])}")

print("\n" + "=" * 80)
print("GANDHINAGAR PLACES (First 15)")
print("=" * 80)
gandhinagar_places = [p for p in parsed_data['places'] if p['city'] == 'Gandhinagar']
print(f"Total Gandhinagar places: {len(gandhinagar_places)}")
for i, place in enumerate(gandhinagar_places[:15], 1):
    print(f"{i}. {place['name']} | category: {place.get('category', 'N/A')}")

print("\n" + "=" * 80)
print("AHMEDABAD PLACES (First 10)")
print("=" * 80)
ahmedabad_places = [p for p in parsed_data['places'] if p['city'] == 'Ahmedabad']
print(f"Total Ahmedabad places: {len(ahmedabad_places)}")
for i, place in enumerate(ahmedabad_places[:10], 1):
    print(f"{i}. {place['name']} | category: {place.get('category', 'N/A')}")

print("\n" + "=" * 80)
print("SURAT PLACES (First 10)")
print("=" * 80)
surat_places = [p for p in parsed_data['places'] if p['city'] == 'Surat']
print(f"Total Surat places: {len(surat_places)}")
for i, place in enumerate(surat_places[:10], 1):
    print(f"{i}. {place['name']} | category: {place.get('category', 'N/A')}")

print("\n" + "=" * 80)
print("RAJKOT PLACES (First 10)")
print("=" * 80)
rajkot_places = [p for p in parsed_data['places'] if p['city'] == 'Rajkot']
print(f"Total Rajkot places: {len(rajkot_places)}")
for i, place in enumerate(rajkot_places[:10], 1):
    print(f"{i}. {place['name']} | category: {place.get('category', 'N/A')}")
