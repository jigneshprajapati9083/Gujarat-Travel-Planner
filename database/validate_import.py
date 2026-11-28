import sqlite3
import json

def validate_database(db_path: str, json_file: str):
    """Validate the imported data"""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    print("=" * 60)
    print("DATABASE VALIDATION REPORT")
    print("=" * 60)
    
    # Check 1: Count documents in JSON
    print("\n1. JSON Document Count:")
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    district_count = len(data.get('district_documents', []))
    print(f"   Total district documents: {district_count}")
    print(f"   Districts: {[doc.get('district_title', '').split(' District')[0] for doc in data.get('district_documents', [])]}")
    
    # Check 2: Database record counts
    print("\n2. Database Record Counts:")
    cursor.execute('SELECT COUNT(*) FROM places')
    places_count = cursor.fetchone()[0]
    print(f"   Total places: {places_count}")
    
    cursor.execute('SELECT COUNT(*) FROM hotels')
    hotels_count = cursor.fetchone()[0]
    print(f"   Total hotels: {hotels_count}")
    
    cursor.execute('SELECT COUNT(*) FROM food')
    food_count = cursor.fetchone()[0]
    print(f"   Total food items: {food_count}")
    
    # Check 3: No empty titles
    print("\n3. Empty Title Check:")
    cursor.execute('SELECT COUNT(*) FROM places WHERE name IS NULL OR name = ""')
    empty_places = cursor.fetchone()[0]
    print(f"   Places with empty names: {empty_places}")
    
    cursor.execute('SELECT COUNT(*) FROM hotels WHERE name IS NULL OR name = ""')
    empty_hotels = cursor.fetchone()[0]
    print(f"   Hotels with empty names: {empty_hotels}")
    
    cursor.execute('SELECT COUNT(*) FROM food WHERE name IS NULL OR name = ""')
    empty_food = cursor.fetchone()[0]
    print(f"   Food items with empty names: {empty_food}")
    
    if empty_places == 0 and empty_hotels == 0 and empty_food == 0:
        print("   [PASS] No empty titles found")
    else:
        print("   [FAIL] Empty titles found")
    
    # Check 4: Ahmedabad data exists and is verified
    print("\n4. Ahmedabad Data Check:")
    cursor.execute('SELECT COUNT(*) FROM places WHERE city LIKE "%Ahmedabad%"')
    ahmedabad_places = cursor.fetchone()[0]
    print(f"   Ahmedabad places: {ahmedabad_places}")
    
    cursor.execute('SELECT COUNT(*) FROM places WHERE city LIKE "%Ahmedabad%" AND source_verified = 1')
    ahmedabad_verified = cursor.fetchone()[0]
    print(f"   Ahmedabad verified places: {ahmedabad_verified}")
    
    if ahmedabad_places > 0 and ahmedabad_verified > 0:
        print("   [PASS] Ahmedabad data exists with verified records")
    else:
        print("   [FAIL] Ahmedabad data missing or not verified")
    
    # Check 5: Multiple other districts can be searched
    print("\n5. District Coverage Check:")
    cursor.execute('SELECT DISTINCT city FROM places WHERE source_verified = 0 ORDER BY city LIMIT 10')
    unverified_cities = [row[0] for row in cursor.fetchall()]
    print(f"   Sample unverified cities/talukas: {unverified_cities}")
    
    cursor.execute('SELECT COUNT(DISTINCT city) FROM places WHERE source_verified = 0')
    unverified_city_count = cursor.fetchone()[0]
    print(f"   Total distinct unverified cities/talukas: {unverified_city_count}")
    
    if unverified_city_count >= 5:
        print("   [PASS] Multiple districts available for search")
    else:
        print("   [FAIL] Insufficient district coverage")
    
    # Check 6: Source verification flag
    print("\n6. Source Verification Check:")
    cursor.execute('SELECT COUNT(*) FROM places WHERE source_verified = 1')
    verified_places = cursor.fetchone()[0]
    print(f"   Verified places (source_verified=1): {verified_places}")
    
    cursor.execute('SELECT COUNT(*) FROM places WHERE source_verified = 0')
    unverified_places = cursor.fetchone()[0]
    print(f"   Unverified places (source_verified=0): {unverified_places}")
    
    if verified_places > 0 and unverified_places > 0:
        print("   [PASS] Both verified and unverified data present")
    else:
        print("   [FAIL] Missing verification flags")
    
    # Check 7: Sample data quality
    print("\n7. Sample Data Quality:")
    cursor.execute('SELECT name, city, category, rating FROM places WHERE source_verified = 0 LIMIT 5')
    sample_places = cursor.fetchall()
    print("   Sample unverified places:")
    for place in sample_places:
        print(f"      - {place['name']} ({place['city']}) - {place['category']} - Rating: {place['rating']}")
    
    cursor.execute('SELECT name, city, rating FROM hotels WHERE source_verified = 0 LIMIT 3')
    sample_hotels = cursor.fetchall()
    print("   Sample unverified hotels:")
    for hotel in sample_hotels:
        print(f"      - {hotel['name']} ({hotel['city']}) - Rating: {hotel['rating']}")
    
    # Summary
    print("\n" + "=" * 60)
    print("VALIDATION SUMMARY")
    print("=" * 60)
    total_checks = 4
    passed_checks = 0
    
    if empty_places == 0 and empty_hotels == 0 and empty_food == 0:
        passed_checks += 1
    if ahmedabad_places > 0 and ahmedabad_verified > 0:
        passed_checks += 1
    if unverified_city_count >= 5:
        passed_checks += 1
    if verified_places > 0 and unverified_places > 0:
        passed_checks += 1
    
    print(f"Checks passed: {passed_checks}/{total_checks}")
    
    if passed_checks == total_checks:
        print("[PASS] ALL CHECKS PASSED")
    else:
        print(f"[FAIL] {total_checks - passed_checks} CHECK(S) FAILED")
    
    conn.close()

if __name__ == '__main__':
    import os
    db_path = os.path.join(os.path.dirname(__file__), 'travel.db')
    json_file = os.path.join(os.path.dirname(__file__), '..', 'gujarat_travel_source_data.json')
    
    validate_database(db_path, json_file)
