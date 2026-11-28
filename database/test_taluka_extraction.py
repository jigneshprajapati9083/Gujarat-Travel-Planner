import re
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

test_lines = [
    "AHMEDABAD CITY TALUKA",
    "BAVLA TALUKA",
    "DASKROI TALUKA",
    "DHANDHUKA TALUKA"
]

print("=" * 80)
print("TESTING TALUKA EXTRACTION")
print("=" * 80)

for line in test_lines:
    match = re.search(r'([A-Z][A-Z\s]+)TALUKA', line)
    if match:
        taluka = match.group(1).strip()
        print(f"\nLine: {line}")
        print(f"  Matched: '{taluka}'")
        print(f"  Ends with ' CITY': {taluka.endswith(' CITY')}")

        if taluka.endswith(' CITY'):
            taluka = taluka[:-5].strip()
            print(f"  After removing ' CITY': '{taluka}'")

        taluka = taluka.title()
        print(f"  After title(): '{taluka}'")
