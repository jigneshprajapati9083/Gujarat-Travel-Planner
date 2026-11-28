import sqlite3
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import os
db_path = os.path.join(os.path.dirname(__file__), 'travel.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("=" * 80)
print("DATABASE SCHEMA INSPECTION")
print("=" * 80)

# Get schema for all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()

print("\nTables in database:")
for table in tables:
    print(f"  - {table[0]}")

print("\n" + "=" * 80)
print("PLACES TABLE SCHEMA")
print("=" * 80)
cursor.execute("PRAGMA table_info(places)")
columns = cursor.fetchall()
for col in columns:
    print(f"  {col[1]} ({col[2]})")

print("\n" + "=" * 80)
print("HOTELS TABLE SCHEMA")
print("=" * 80)
cursor.execute("PRAGMA table_info(hotels)")
columns = cursor.fetchall()
for col in columns:
    print(f"  {col[1]} ({col[2]})")

print("\n" + "=" * 80)
print("FOOD TABLE SCHEMA")
print("=" * 80)
cursor.execute("PRAGMA table_info(food)")
columns = cursor.fetchall()
for col in columns:
    print(f"  {col[1]} ({col[2]})")

print("\n" + "=" * 80)
print("HOW DISTRICT NAMES ARE MAPPED")
print("=" * 80)
print("\nThe 'city' field stores the district/taluka name:")
print("  - For district-level places: city = district name (e.g., 'Gandhinagar')")
print("  - For taluka-level places: city = taluka name (e.g., 'Kalol', 'Dehgam')")
print("\nThis is the field used for filtering in the API query:")
print("  SELECT * FROM places WHERE city = ?")

print("\n" + "=" * 80)
print("SAMPLE: HOW GANDHINAGAR DATA IS STORED")
print("=" * 80)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()
cursor.execute('SELECT name, city, state, category FROM places WHERE city = "Gandhinagar" LIMIT 10')
rows = cursor.fetchall()
for row in rows:
    print(f"  Name: {row['name']:<30} | City: {row['city']:<15} | Category: {row['category']}")

print("\n" + "=" * 80)
print("SAMPLE: HOW TALUKA DATA IS STORED (Kalol is in Gandhinagar district)")
print("=" * 80)
cursor.execute('SELECT name, city, state, category FROM places WHERE city = "Kalol" LIMIT 5')
rows = cursor.fetchall()
for row in rows:
    print(f"  Name: {row['name']:<30} | City: {row['city']:<15} | Category: {row['category']}")

conn.close()
