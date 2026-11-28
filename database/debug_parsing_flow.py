import sys
import io
sys.path.insert(0, r'C:\Users\Jignesh Prajapati\Desktop\New folder\travel_planner\database')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from import_gujarat_data import parse_gujarat_data, extract_taluka_name

json_file = r'C:\Users\Jignesh Prajapati\Desktop\New folder\travel_planner\gujarat_travel_source_data.json'

import json
with open(json_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=" * 80)
print("DEBUGGING AHMEDABAD PARSING FLOW")
print("=" * 80)

for district_doc in data.get('district_documents', []):
    district_title = district_doc.get('district_title', '')
    if 'Ahmedabad' in district_title:
        print(f"\nDistrict: {district_title}")

        for page in district_doc.get('pages', []):
            text = page.get('text', '')
            lines = text.split('\n')

            current_taluka = None

            for line in lines[:30]:  # First 30 lines
                # Check for taluka header
                taluka_match = extract_taluka_name(line)
                if taluka_match:
                    current_taluka = taluka_match
                    print(f"\nFound taluka: '{current_taluka}'")
                    print(f"  From line: {line.strip()}")
                    continue

                # Try to parse as place
                if ':' in line and current_taluka:
                    parts = line.split(':')
                    name = parts[0].strip()
                    if len(name) > 3 and len(name) < 100:
                        # Normalize
                        city = current_taluka
                        if city.endswith(' City'):
                            city = city[:-6].strip()
                        print(f"  Place: '{name}' -> city: '{city}'")
