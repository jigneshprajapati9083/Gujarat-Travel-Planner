import sqlite3
import sys
import io

# Set UTF-8 encoding for Windows console
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import os
db_path = os.path.join(os.path.dirname(__file__), 'travel.db')
conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("=" * 80)
print("GANDHINAGAR DATA SAMPLE")
print("=" * 80)
cursor.execute('SELECT name, city, description FROM places WHERE city = "Gandhinagar" LIMIT 20')
rows = cursor.fetchall()
for r in rows:
    desc = r["description"][:60] if r["description"] else ""
    print(f'{r["name"]} | {r["city"]} | {desc}...')

print("\n" + "=" * 80)
print("AHMEDABAD DATA SAMPLE")
print("=" * 80)
cursor.execute('SELECT name, city, description FROM places WHERE city = "Ahmedabad" LIMIT 20')
rows = cursor.fetchall()
for r in rows:
    desc = r["description"][:60] if r["description"] else ""
    print(f'{r["name"]} | {r["city"]} | {desc}...')

conn.close()
