import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), 'travel.db')
conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("=" * 60)
print("DATABASE INSPECTION - CITY FIELD VALUES")
print("=" * 60)

# Check all distinct city values
cursor.execute('SELECT DISTINCT city FROM places ORDER BY city')
cities = cursor.fetchall()

print(f"\nTotal distinct cities in places table: {len(cities)}")
print("\nCities list:")
for i, row in enumerate(cities, 1):
    print(f"{i}. {row['city']}")

# Check Gandhinagar specifically
print("\n" + "=" * 60)
print("GANDHINAGAR DATA CHECK")
print("=" * 60)
cursor.execute('SELECT * FROM places WHERE city LIKE "%Gandhinagar%"')
gandhinagar_places = cursor.fetchall()
print(f"Places with 'Gandhinagar' in city field: {len(gandhinagar_places)}")
for place in gandhinagar_places[:5]:
    print(f"  - {place['name']} | city: {place['city']}")

# Check Ahmedabad
print("\n" + "=" * 60)
print("AHMEDABAD DATA CHECK")
print("=" * 60)
cursor.execute('SELECT * FROM places WHERE city LIKE "%Ahmedabad%"')
ahmedabad_places = cursor.fetchall()
print(f"Places with 'Ahmedabad' in city field: {len(ahmedabad_places)}")
print("Sample Ahmedabad places:")
for place in ahmedabad_places[:5]:
    print(f"  - {place['name']} | city: {place['city']}")

# Check what happens with exact match
print("\n" + "=" * 60)
print("EXACT MATCH TEST")
print("=" * 60)
cursor.execute('SELECT * FROM places WHERE city = "Gandhinagar"')
exact_gandhinagar = cursor.fetchall()
print(f"Exact match 'Gandhinagar': {len(exact_gandhinagar)}")

cursor.execute('SELECT * FROM places WHERE city = "Ahmedabad"')
exact_ahmedabad = cursor.fetchall()
print(f"Exact match 'Ahmedabad': {len(exact_ahmedabad)}")

conn.close()
