import sqlite3
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import os
db_path = os.path.join(os.path.dirname(__file__), 'travel.db')
conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("=" * 80)
print("CHECKING DATA SOURCE - ARE SAMPLE DATA OR JSON DATA IN USE?")
print("=" * 80)

# Check source_verified field
cursor.execute('SELECT source_verified, COUNT(*) as count FROM places GROUP BY source_verified')
results = cursor.fetchall()
print("\nPlaces by source_verified:")
for row in results:
    source = "JSON import (unverified)" if row['source_verified'] == 0 else "init_db.py (verified sample)"
    print(f"  source_verified={row['source_verified']}: {row['count']} records - {source}")

cursor.execute('SELECT source_verified, COUNT(*) as count FROM hotels GROUP BY source_verified')
results = cursor.fetchall()
print("\nHotels by source_verified:")
for row in results:
    source = "JSON import (unverified)" if row['source_verified'] == 0 else "init_db.py (verified sample)"
    print(f"  source_verified={row['source_verified']}: {row['count']} records - {source}")

cursor.execute('SELECT source_verified, COUNT(*) as count FROM food GROUP BY source_verified')
results = cursor.fetchall()
print("\nFood by source_verified:")
for row in results:
    source = "JSON import (unverified)" if row['source_verified'] == 0 else "init_db.py (verified sample)"
    print(f"  source_verified={row['source_verified']}: {row['count']} records - {source}")

print("\n" + "=" * 80)
print("TOTAL RECORDS IN DATABASE")
print("=" * 80)
cursor.execute('SELECT COUNT(*) as count FROM places')
print(f"Total places: {cursor.fetchone()['count']}")

cursor.execute('SELECT COUNT(*) as count FROM hotels')
print(f"Total hotels: {cursor.fetchone()['count']}")

cursor.execute('SELECT COUNT(*) as count FROM food')
print(f"Total food: {cursor.fetchone()['count']}")

conn.close()
