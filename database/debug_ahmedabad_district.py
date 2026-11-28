import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

json_file = r'C:\Users\Jignesh Prajapati\Desktop\New folder\travel_planner\gujarat_travel_source_data.json'

with open(json_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=" * 80)
print("AHMEDABAD DISTRICT DOCUMENT INSPECTION")
print("=" * 80)

for district_doc in data.get('district_documents', []):
    district_title = district_doc.get('district_title', '')
    if 'Ahmedabad' in district_title:
        print(f"\nDistrict Title: {district_title}")
        print(f"Page Count: {district_doc.get('page_count', 0)}")

        # Show first page text snippet
        first_page = district_doc.get('pages', [{}])[0]
        text = first_page.get('text', '')
        print(f"\nFirst 500 characters of page 1:")
        print(text[:500])

        # Check for taluka headers
        print("\n" + "=" * 80)
        print("SEARCHING FOR TALUKA HEADERS")
        print("=" * 80)
        lines = text.split('\n')
        for i, line in enumerate(lines[:50], 1):
            if 'TALUKA' in line.upper() or 'Taluka' in line:
                print(f"Line {i}: {line}")
