import sqlite3
import sys
import io
import os

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

db_path = os.path.join(os.path.dirname(__file__), 'travel.db')
conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("=" * 80)
print("SIMULATING FRONTEND REQUEST: /api/places/Gandhinagar")
print("=" * 80)

# This is exactly what the backend does (district and city matching)
cursor.execute('SELECT * FROM places WHERE LOWER(city) = ? OR LOWER(district) = ?', ('gandhinagar', 'gandhinagar'))
places = cursor.fetchall()

print(f"\nTotal places returned: {len(places)}")
print("\nFirst 15 places:")
for i, place in enumerate(places[:15], 1):
    category = place['category'] if place['category'] else 'N/A'
    print(f"{i}. {place['name']} | city: {place['city']} | category: {category}")

# Check if Ahmedabad places are being returned
print("\n" + "=" * 80)
print("CHECKING IF AHMEDABAD PLACES ARE LEAKING IN")
print("=" * 80)
cursor.execute('SELECT * FROM places WHERE city = ?', ('Ahmedabad',))
ahmedabad_places = cursor.fetchall()
print(f"Total Ahmedabad places in DB: {len(ahmedabad_places)}")

# Check if any Ahmedabad place has city='Gandhinagar'
print("\nChecking if Sabarmati Ashram is stored with city='Gandhinagar':")
cursor.execute('SELECT * FROM places WHERE name LIKE ?', ('%Sabarmati Ashram%',))
sabarmati = cursor.fetchall()
for row in sabarmati:
    print(f"  Name: {row['name']} | City: {row['city']}")

print("\nChecking if Kankaria Lake is stored with city='Gandhinagar':")
cursor.execute('SELECT * FROM places WHERE name LIKE ?', ('%Kankaria Lake%',))
kankaria = cursor.fetchall()
for row in kankaria:
    print(f"  Name: {row['name']} | City: {row['city']}")

print("\nChecking if Adalaj Stepwell is stored with city='Gandhinagar':")
cursor.execute('SELECT * FROM places WHERE name LIKE ?', ('%Adalaj Stepwell%',))
adalaj = cursor.fetchall()
for row in adalaj:
    print(f"  Name: {row['name']} | City: {row['city']}")

# District leakage checks for Surat and Narmada
print("\n" + "=" * 80)
print("CHECKING SURAT AND NARMADA DISTRICT ISOLATION")
print("=" * 80)
cursor.execute('SELECT * FROM places WHERE (LOWER(city) = ? OR LOWER(district) = ?) AND LOWER(name) LIKE ?', ('surat', 'surat', '%zarwani%'))
surat_zarwani = cursor.fetchall()
print(f"Zarwani Waterfalls leaking in Surat: {len(surat_zarwani)} (PASS if 0)")
assert len(surat_zarwani) == 0, f"Error: Zarwani Waterfalls found in Surat results: {surat_zarwani}"

cursor.execute('SELECT * FROM places WHERE (LOWER(city) = ? OR LOWER(district) = ?) AND LOWER(name) LIKE ?', ('narmada', 'narmada', '%zarwani%'))
narmada_zarwani = cursor.fetchall()
print(f"Zarwani Waterfalls correctly in Narmada: {len(narmada_zarwani)} (PASS if >= 1)")
assert len(narmada_zarwani) >= 1, "Error: Zarwani Waterfalls not found in Narmada!"

cursor.execute('SELECT * FROM places WHERE LOWER(district) = ? AND LOWER(name) LIKE ?', ('surat', '%swaraj ashram%'))
bardoli_ashram = cursor.fetchall()
print(f"Bardoli Swaraj Ashram in Surat: {len(bardoli_ashram)} (PASS if >= 1)")
for row in bardoli_ashram:
    print(f"  Name: {row['name']} | City: {row['city']} | District: {row['district']}")
assert len(bardoli_ashram) >= 1 and bardoli_ashram[0]['city'] == 'Bardoli', "Error: Bardoli Swaraj Ashram not correctly assigned to Bardoli!"

# Dahod district verification
print("\n" + "=" * 80)
print("CHECKING DAHOD DISTRICT EXTRACTION")
print("=" * 80)
cursor.execute('SELECT COUNT(*) FROM places WHERE district = ?', ('Dahod',))
dahod_count = cursor.fetchone()[0]
print(f"Total places for Dahod district: {dahod_count} (PASS if > 0)")
assert dahod_count > 0, "Error: Dahod district has no places!"

# Cleanliness check (no 'Official' or 'None Inside' as city)
cursor.execute("SELECT COUNT(*) FROM places WHERE city IN ('Official', 'None Inside', 'None In', 'Complete', 'Bisects', 'Traverses The')")
bad_cities = cursor.fetchone()[0]
print(f"Places with corrupted city tokens: {bad_cities} (PASS if 0)")
assert bad_cities == 0, f"Error: Found {bad_cities} places with corrupted city names!"

print("\nALL DISTRICT ISOLATION AND LEAKAGE CHECKS PASSED!")

conn.close()
