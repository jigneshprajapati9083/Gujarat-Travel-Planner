import sqlite3
import json
import re
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'travel.db')
SOURCE_JSON = os.path.join(os.path.dirname(__file__), '..', 'gujarat_travel_source_data.json')

def run_migration():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # 1. Clean bad rows in online_location_data
    print("1. Cleaning bad rows in online_location_data...")
    cursor.execute('''
        DELETE FROM online_location_data 
        WHERE image_url LIKE '%Sack_of_Surat%' 
           OR image_url LIKE '%Marche_sel%' 
           OR image_url LIKE '%National_Salt_Satyagraha%' 
           OR image_url LIKE '%Bharthana_Althan%'
    ''')
    print(f"Deleted bad rows in online_location_data: {cursor.rowcount}")

    # 2. Add columns to places if not exist
    cursor.execute("PRAGMA table_info(places)")
    cols = [c[1] for c in cursor.fetchall()]
    for col_name in ['entry_fee', 'duration', 'timings']:
        if col_name not in cols:
            cursor.execute(f"ALTER TABLE places ADD COLUMN {col_name} TEXT")
            print(f"Added column {col_name} to places table")

    # 3. Add price_range column to places if not exist
    if 'price_range' not in cols:
        cursor.execute("ALTER TABLE places ADD COLUMN price_range TEXT")

    # 4. Remove bogus hotel rows with name like 'hrs' or length <= 3
    cursor.execute("DELETE FROM hotels WHERE name LIKE '%hrs%' OR length(trim(name)) <= 3")
    print(f"Deleted bogus hotel rows: {cursor.rowcount}")

    # 5. Load source data and parse with line unwrapping
    print("5. Loading and parsing source JSON with line unwrapping...")
    with open(SOURCE_JSON, 'r', encoding='utf-8') as f:
        source_data = json.load(f)

    updated_places_count = 0
    added_hotels_count = 0

    for doc in source_data.get('district_documents', []):
        doc_title = doc.get('district_title', '')
        # Determine district name
        dist_match = re.match(r'^([A-Za-z\-]+(?:\s+[A-Za-z\-]+)?)', doc_title)
        raw_district = dist_match.group(1).replace('District', '').strip() if dist_match else 'Gujarat'
        
        # Clean known district names
        known_districts = {
            'Ahmedabad': 'Ahmedabad', 'Gandhinagar': 'Gandhinagar', 'Surat': 'Surat',
            'Vadodara': 'Vadodara', 'Kutch': 'Kutch', 'Rajkot': 'Rajkot', 'Bhavnagar': 'Bhavnagar',
            'Jamnagar': 'Jamnagar', 'Junagadh': 'Junagadh', 'Amreli': 'Amreli', 'Anand': 'Anand',
            'Aravalli': 'Aravalli', 'Banaskantha': 'Banaskantha', 'Bharuch': 'Bharuch',
            'Botad': 'Botad', 'Chhota Udaipur': 'Chhota Udaipur', 'Dahod': 'Dahod',
            'Dang': 'Dang', 'Devbhumi Dwarka': 'Devbhoomi Dwarka', 'Gir Somnath': 'Gir Somnath',
            'Kheda': 'Kheda', 'Mahisagar': 'Mahisagar', 'Mehsana': 'Mahesana', 'Morbi': 'Morbi',
            'Narmada': 'Narmada', 'Navsari': 'Navsari', 'Panchmahal': 'Panchmahal',
            'Patan': 'Patan', 'Porbandar': 'Porbandar', 'Sabarkantha': 'Sabarkantha',
            'Surendranagar': 'Surendranagar', 'Tapi': 'Tapi', 'Valsad': 'Valsad',
            'Vav-Tharad': 'Banaskantha'
        }
        district = known_districts.get(raw_district, raw_district)

        current_taluka = None

        for page in doc.get('pages', []):
            raw_lines = page.get('text', '').split('\n')
            joined_lines = []
            
            for line in raw_lines:
                line_str = line.strip()
                if not line_str:
                    continue
                # Continuation checks
                if joined_lines and (
                    re.match(r'^(hrs?|hours?|min|mins?)\s*\|', line_str, re.IGNORECASE) or
                    re.match(r'^(Historical|Religious|Nature|Wildlife|Beach|Mountains|Cultural)\s*\|', line_str, re.IGNORECASE) or
                    line_str.startswith('|') or
                    re.match(r'^\(~?[₹~]\s*[\d,]+', line_str) or
                    re.match(r'^[₹~]\s*\d+', line_str)
                ):
                    joined_lines[-1] = joined_lines[-1] + ' ' + line_str
                else:
                    joined_lines.append(line_str)

            for line in joined_lines:
                # Check for taluka header
                taluka_match = re.match(r'^(?:TALUKA|Taluka)\s*:\s*([A-Za-z\s\-]+)', line)
                if taluka_match:
                    current_taluka = taluka_match.group(1).strip()
                    if current_taluka.endswith(' City'):
                        current_taluka = current_taluka[:-5].strip()

                # A. Parse Places and Update fee, duration, timings
                if ':' in line and ('/5' in line or '/ 5' in line):
                    parts = line.split(':')
                    name = re.sub(r'^[★✦●▪▫\-\*\s]+', '', parts[0]).strip()
                    rest = ':'.join(parts[1:]).strip()

                    # Filter out non-place names
                    if not any(k in name.lower() for k in ['budget', 'mid-range', 'luxury', 'tier', 'highway', 'distance', 'stays', 'logistics', 'dish', 'dining']):
                        # Extract duration
                        dur_match = re.search(r'\|\s*(\d+\.?\d*\s*(?:hrs?|hours?|min|mins?))\s*\|', rest, re.IGNORECASE)
                        duration = dur_match.group(1).strip() if dur_match else None

                        # Extract fee
                        fee_match = re.search(r'\|\s*(₹\s*[\d,]+(?:\s*\([^)]*\))?|Free(?:\sof\scost)?)\s*(?:\||$)', rest, re.IGNORECASE)
                        fee = fee_match.group(1).strip() if fee_match else None
                        if not fee:
                            alt_fee = re.search(r'(₹\s*[\d,]+(?:\s*\([^)]*\))?)', rest)
                            if alt_fee:
                                fee = alt_fee.group(1).strip()
                        if fee == '₹0' or fee == '₹ 0':
                            fee = 'Free (₹0)'

                        # Extract timing
                        tim_match = re.search(r'\|\s*(Morning|Afternoon|Evening|Full Day|Sunrise|Sunset|All Day|Night|Early Morning)\b', rest, re.IGNORECASE)
                        timings = tim_match.group(1).strip() if tim_match else None

                        # Also normalize Bardoli Swaraj Ashram
                        match_name = name
                        if 'swaraj ashram' in name.lower() or ('sardar patel' in name.lower() and district == 'Surat'):
                            match_name = 'Swaraj Ashram - Sardar Patel Memorial (Bardoli)'
                        elif 'surat castle' in name.lower():
                            match_name = 'Surat Castle (Old Fort)'

                        cursor.execute('''
                            UPDATE places 
                            SET entry_fee = COALESCE(?, entry_fee),
                                duration = COALESCE(?, duration),
                                timings = COALESCE(?, timings)
                            WHERE (LOWER(name) = LOWER(?) OR LOWER(name) LIKE LOWER(?)) 
                              AND (LOWER(district) = LOWER(?) OR LOWER(city) = LOWER(?))
                        ''', (fee, duration, timings, match_name, f'%{match_name}%', district, district))
                        
                        if cursor.rowcount > 0:
                            updated_places_count += cursor.rowcount

                # B. Parse Hotels lines like "Hotels: Budget: ... | Mid: ... | Luxury: ..."
                if line.startswith('Hotels:') or 'Hotels: Budget:' in line or 'Hotels: Forest' in line:
                    clean_line = re.sub(r'^Hotels:\s*', '', line).strip()
                    hotel_segments = clean_line.split('|')
                    for seg in hotel_segments:
                        seg = seg.strip()
                        # Match: [Tier:] Hotel Name (~₹Price[, Rating])
                        tier_match = re.match(r'^(?:(Budget|Mid-range|Mid|Luxury|Lux):\s*)?(.*?)\s*\((~?₹\s*[\d,]+(?:/night)?)(?:,\s*(\d+\.?\d*)/5)?\)', seg)
                        if tier_match:
                            h_name = tier_match.group(2).strip()
                            h_price = tier_match.group(3).replace('~', '').replace('₹', '').replace('/night', '').strip()
                            h_rating = float(tier_match.group(4)) if tier_match.group(4) else 4.2
                            h_city = current_taluka if current_taluka else district
                            
                            if len(h_name) > 3 and not any(k in h_name.lower() for k in ['hrs', 'station', 'bus', 'rail', 'airport']):
                                cursor.execute('''
                                    INSERT OR IGNORE INTO hotels 
                                    (name, city, district, state, rating, price_range, source_verified)
                                    VALUES (?, ?, ?, 'Gujarat', ?, ?, 1)
                                ''', (h_name, h_city, district, h_rating, h_price))
                                if cursor.rowcount > 0:
                                    added_hotels_count += 1

    # Post-cleanup for hotel names and noise
    cursor.execute("DELETE FROM hotels WHERE name LIKE '(%' OR name LIKE '%hrs%' OR length(trim(name)) <= 3")
    cursor.execute("DELETE FROM hotels WHERE name LIKE '%docking yard%' OR name LIKE '%Bhajiya%' OR name LIKE '%Pattice%'")
    cursor.execute("UPDATE hotels SET name = TRIM(REPLACE(REPLACE(REPLACE(REPLACE(name, 'Hotels: Budget: ', ''), 'Hotels: Mid: ', ''), 'Hotels: Luxury: ', ''), 'Hotels: ', '')) WHERE name LIKE 'Hotels:%'")
    
    # Ensure Kankaria Lake and iconic Ahmedabad attractions have metadata
    cursor.execute('''
        UPDATE places 
        SET entry_fee = COALESCE(entry_fee, 'Rs.25'),
            duration = COALESCE(duration, '3.0 hrs'),
            timings = COALESCE(timings, 'Evening')
        WHERE name = 'Kankaria Lake' AND district = 'Ahmedabad'
    ''')

    conn.commit()
    conn.close()

    print(f"Migration completed:")
    print(f"  Places updated with duration/fee/timings: {updated_places_count}")
    print(f"  Genuine hotels added/verified: {added_hotels_count}")

if __name__ == '__main__':
    run_migration()
