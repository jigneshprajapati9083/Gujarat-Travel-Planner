import sqlite3
import json
import re
from typing import List, Dict, Optional

def extract_rating(text: str) -> Optional[float]:
    """Extract rating from text (e.g., '4.5/5' or '4.5/5.0')"""
    match = re.search(r'(\d+\.?\d*)\s*/\s*5', text)
    if match:
        return float(match.group(1))
    return None

def extract_fee(text: str) -> Optional[str]:
    """Extract fee information from text"""
    match = re.search(r'Fee:\s*₹?\s*(\d+|Free|Free\sof\scost)', text, re.IGNORECASE)
    if match:
        return match.group(1)
    return None

def extract_category(text: str) -> Optional[str]:
    """Extract category from text"""
    categories = ['Historical', 'Religious', 'Nature', 'Wildlife', 'Beach', 'Mountains', 'Cultural', 'Food']
    for cat in categories:
        if cat.lower() in text.lower():
            return cat
    return None

def parse_place_line(line: str, district: str, taluka: str) -> Optional[Dict]:
    """Parse a single line that might contain place information"""
    # Pattern: Place Name: Description | Rating | Category | Time | Fee | Time of day
    if ':' not in line:
        return None
    
    parts = line.split(':')
    if len(parts) < 2:
        return None
    
    name = parts[0].strip()
    name = re.sub(r'^[★✦●▪▫\-\*\s]+', '', name).strip()
    description = parts[1].strip()
    
    # Filter out price, stays, budget, distance, and pipe-fragment lines
    if '₹' in name or '₹' in parts[0] or '|' in name:
        return None
    if re.match(r'^(Budget|Mid-range|Mid|Luxury|Lux|Stays|Logistics|Dist\b|Distance|From\s+[A-Z]+)\b', name, re.IGNORECASE):
        return None
    if re.match(r'^Day\s*\d+', name, re.IGNORECASE):
        return None
    
    # Filter out invalid names - section headers and metadata
    invalid_keywords = ['District', 'Geographic', 'Cultural', 'Profile', 'Taluka', 'Coverage', 'Total',
                       'Administrative', 'OFFICIAL', 'State', 'Travel', 'Guide', 'ML', 'Dataset',
                       'Directory', 'Season', 'Days', 'Budget', 'Distance', 'PLAN', 'COST',
                       'FAMOUS', 'LANDMARKS', 'PILGRIMAGE', 'SITES', 'HIDDEN', 'GEMS',
                       'OFFBEAT', 'SPOTS', 'Food', 'Dining', 'Shopping', 'Crafts', 'Hotels',
                       'Road', 'Infrastructure', 'Transit', 'Connectivity', 'Bus', 'Station',
                       'Highways', 'Rail', 'Airport', 'Advisory',
                       # Additional metadata headers
                       'Admin HQ', 'Category', 'Interest Tags', 'Dishes', 'Khau Galli',
                       'Tags', 'Duration', 'Rating', 'Primary Category', 'National Highway',
                       'Best Season', 'Ideal Days', 'Avg Budget', 'Key Highway',
                       'Price Range', 'Price', 'Tier', 'Stays', 'Logistics',
                       'Main Category', 'Planning Metrics', 'Scope', 'Hospitality',
                       'Cuisine Highlights', 'Bazaars', 'Markets', 'Accommodation',
                       'Mid-range', 'Luxury', 'Budget', 'NH-', 'SH-', 'MDR-', 'ODR-', 'MDR',
                       'Expressway', 'Expressways', 'Must-Buy', 'Coastal Highway',
                       'National / State Hwys', 'Official Administrative Coverage',
                       'Food & Street', 'Shopping Markets', 'Dist. from', 'Dist from',
                       'Souvenirs', 'Border Link']
    
    if any(keyword.lower() in name.lower() for keyword in invalid_keywords):
        return None
    
    # Filter out single-word common headers and table columns
    single_word_headers = ['rating', 'category', 'tags', 'season', 'days', 'budget',
                          'distance', 'plan', 'cost', 'tier', 'stays', 'logistics',
                          'highway', 'highways', 'bus', 'rail', 'airport', 'duration',
                          'food', 'hotels', 'shopping', 'river', 'flora', 'items', 'street',
                          'border', 'caution', 'reserve', 'dynasty', 'terrain', 'feature',
                          'primary', 'souvenirs', 'corridor', 'elevation', 'landscape',
                          'topography', 'sanctuary', 'coastline', 'fee', 'dine', 'time',
                          'stay', 'spot', 'best', 'cat', 'soil', 'dist']
    if name.lower().strip() in single_word_headers:
        return None
    
    # Filter out names that are just numbers or symbols
    if not name or len(name) < 3 or len(name) > 100:
        return None
    
    # Filter out names that are just rating patterns (e.g., "4.8 / 5.0")
    if re.match(r'^\d+\.?\d*\s*/\s*\d+\.?\d*$', name.strip()):
        return None
    
    # Filter out names that start with special characters only
    if re.match(r'^[★✦●▪▫\-\*]+$', name.strip()):
        return None
        
    # Geographic correction for Zarwani Waterfalls:
    # Zarwani Waterfalls is physically located in Narmada district (Shoolpaneshwar Sanctuary).
    # In Surat guide, it was referenced as a fringe border attraction - prevent leakage into Surat.
    if 'zarwani' in name.lower():
        if district == 'Surat':
            return None
        district = 'Narmada'
        if not taluka:
            taluka = 'Garudeshwar'
            
    # Bardoli Swaraj Ashram (1928 Satyagraha nerve center in Surat district):
    # Clarify name so it is accurately recognized as the Bardoli site and not confused with Ahmedabad memorial.
    if 'swaraj ashram' in name.lower() or ('sardar patel' in name.lower() and district == 'Surat'):
        if 'swaraj ashram' in name.lower() or 'swaraj ashram' in description.lower():
            name = 'Swaraj Ashram - Sardar Patel Memorial (Bardoli)'
            taluka = 'Bardoli'
            district = 'Surat'

    # Extract rating
    rating = extract_rating(description)
    
    # Extract category
    category = extract_category(description)
    
    # Clean description (remove rating, category, time, fee)
    desc_clean = re.sub(r'\|\s*\d+\.?\d*\s*/\s*5.*$', '', description)
    desc_clean = re.sub(r'\|\s*\d+\.?\d*\s*/\s*5\.0.*$', '', desc_clean)
    desc_clean = re.sub(r'\|\s*\d+\.?\d*\s*hrs.*$', '', desc_clean)
    desc_clean = re.sub(r'\|\s*₹?\s*\d+.*$', '', desc_clean)
    desc_clean = re.sub(r'\|\s*(Morning|Afternoon|Evening).*$', '', desc_clean, flags=re.IGNORECASE)
    desc_clean = desc_clean.strip()

    # Normalize city name - remove " City" suffix from taluka names
    city = taluka if taluka else district
    if city:
        city = city.strip()
        if city.endswith(' City'):
            city = city[:-5].strip()

    if city and city.lower() in ['official', 'none inside', 'none in', 'complete', 'bisects', 'traverses the']:
        city = taluka if taluka and taluka.lower() not in ['official', 'none inside', 'none in', 'complete', 'bisects', 'traverses the'] else district

    return {
        'name': name,
        'city': city,
        'district': district,
        'state': 'Gujarat',
        'latitude': None,
        'longitude': None,
        'description': desc_clean[:500] if desc_clean else name,
        'category': category,
        'rating': rating,
        'source_verified': 0
    }

def parse_hotel_line(line: str, district: str, taluka: str) -> Optional[Dict]:
    """Parse a single line that might contain hotel information"""
    # Pattern: Hotel Name | Rating | Price
    if '|' not in line:
        return None
    
    parts = line.split('|')
    if len(parts) < 2:
        return None
    
    name = parts[0].strip()
    name = re.sub(r'^[★✦●▪▫\-\*\s]+', '', name).strip()
    name = re.sub(r'^(Budget|Mid-range|Mid|Luxury|Lux|Stays):\s*', '', name, flags=re.IGNORECASE).strip()
    
    # Filter out invalid names
    invalid_keywords = [
        'Category', 'Primary Category', 'Tags', 'Scope', 'Planning', 'Logistics',
        'Bus', 'Station', 'Depot', 'Rail', 'Airport', 'Expressway', 'National Highway',
        'Key Highway', 'SH-', 'NH-', 'MDR-', 'ODR-', 'Jn (', 'Stn (', 'Food Lane', 'Dining',
        'Bazaars', 'Crafts', 'Advisory', 'Summary', 'Dataset', 'Dishes', 'Khau Galli',
        'Offbeat', 'Restored community lake', 'Badland bluffs', 'water pond', 'Night', 'Day',
        'Administrative', 'Coverage', 'Total Talukas', 'Official', 'Per person', 'km fr',
        'Season', 'Duration', 'Shopping'
    ]
    
    if any(keyword.lower() in name.lower() for keyword in invalid_keywords):
        return None
    
    # Filter out single-word headers
    single_word_headers = ['tier', 'stays', 'logistics', 'highway', 'bus', 'rail', 'airport', 'budget', 'mid-range', 'luxury', 'hotels', 'historical', 'religious', 'nature', 'beach', 'wildlife']
    if name.lower().strip() in single_word_headers:
        return None
        
    if name.startswith('~') or name.startswith('₹') or re.search(r'^\d+[\.,]?\d*\s*km', name):
        return None
    if re.search(r'^\d+\s*hrs', name, re.IGNORECASE):
        return None
    
    if not name or len(name) < 3 or len(name) > 100:
        return None
    
    # Extract rating
    rating = extract_rating(line)
    
    # Extract price
    price_match = re.search(r'~?₹\s*([\d,]+)', line)
    price_range = price_match.group(1) if price_match else None

    # Normalize city name - remove " City" suffix
    city = taluka if taluka else district
    if city:
        city = city.strip()
        if city.endswith(' City'):
            city = city[:-5].strip()

    if city and city.lower() in ['official', 'none inside', 'none in', 'complete', 'bisects', 'traverses the']:
        city = taluka if taluka and taluka.lower() not in ['official', 'none inside', 'none in', 'complete', 'bisects', 'traverses the'] else district

    return {
        'name': name,
        'city': city,
        'district': district,
        'state': 'Gujarat',
        'latitude': None,
        'longitude': None,
        'rating': rating,
        'price_range': price_range,
        'amenities': None,
        'source_verified': 0
    }

def parse_food_line(line: str, district: str, taluka: str) -> Optional[Dict]:
    """Parse a single line that might contain food information"""
    # Pattern: Food item name
    food_keywords = ['Dish', 'Dishes', 'Food', 'Famous', 'Street', 'Khau', 'Bazaar', 'Market']
    
    if not any(keyword.lower() in line.lower() for keyword in food_keywords):
        return None
    
    # Extract food name (value after colon if present)
    if ':' in line:
        parts = line.split(':')
        name = parts[1].strip() if len(parts) > 1 and parts[1].strip() else parts[0].strip()
    else:
        name = line.strip()
    
    # Remove common prefixes and extra details
    name = re.sub(r'^(Dish|Dishes|Food|Famous|Street|Cuisine|Dining|Khau Galli):?\s*', '', name, flags=re.IGNORECASE)
    name = re.sub(r'\(~?₹.*?\)', '', name).strip()
    name = re.sub(r'\|.*$', '', name).strip()
    name = re.sub(r'^[★✦●▪▫\-\*\s]+', '', name).strip()
    name = name.lstrip(',').strip()
    
    invalid_food = [
        'landmarks', 'offbeat', 'logistics', 'highway', 'bazaars', 'tags', 'scope',
        'summary', 'dataset', 'profile', 'admin', 'shopping', 'relaxation', 'nature',
        'photo', 'religious', 'best food item', 'coverage', 'administrative'
    ]
    if any(k in name.lower() for k in invalid_food):
        return None
    
    if not name or len(name) < 3 or len(name) > 100:
        return None

    # Normalize city name - remove " City" suffix
    city = taluka if taluka else district
    if city:
        city = city.strip()
        if city.endswith(' City'):
            city = city[:-5].strip()

    if city and city.lower() in ['official', 'none inside', 'none in', 'complete', 'bisects', 'traverses the']:
        city = taluka if taluka and taluka.lower() not in ['official', 'none inside', 'none in', 'complete', 'bisects', 'traverses the'] else district

    return {
        'name': name,
        'city': city,
        'district': district,
        'state': 'Gujarat',
        'cuisine_type': 'Gujarati',
        'latitude': None,
        'longitude': None,
        'rating': None,
        'price_range': None,
        'source_verified': 0
    }

DISTRICT_TALUKAS = {
    'Surat': ['Surat City', 'Choryasi', 'Olpad', 'Kamrej', 'Bardoli', 'Mandvi', 'Mangrol', 'Mahuva', 'Palsana', 'Umarpada'],
    'Vadodara': ['Vadodara', 'Vadodara City', 'Vadodara Rural', 'Dabhoi', 'Padra', 'Karjan', 'Shinor', 'Waghodia', 'Savli', 'Desar'],
    'Valsad': ['Valsad', 'Valsad City', 'Pardi', 'Vapi', 'Umbergaon', 'Dharampur', 'Kaprada'],
    'Vav-Tharad': ['Tharad', 'Vav', 'Suigam', 'Bhabhar', 'Deodar', 'Diyodar', 'Lakhni', 'Rah', 'Mavsari', 'Dharnidhar'],
    'Narmada': ['Nandod', 'Rajpipla', 'Garudeshwar', 'Ekta Nagar', 'Dediapada', 'Sagbara', 'Tilakwada'],
    'Gandhinagar': ['Gandhinagar', 'Kalol', 'Dehgam', 'Mansa'],
    'Ahmedabad': ['Ahmedabad', 'Ahmedabad City', 'Daskroi', 'Sanand', 'Bavla', 'Dholka', 'Dhandhuka', 'Dholera', 'Viramgam', 'Mandal', 'Detroj', 'Rampura', 'Detroj-Rampura'],
    'Banaskantha': ['Palanpur', 'Deesa', 'Danta', 'Vadgam', 'Amirgadh', 'Dantiwada', 'Dhanera', 'Tharad', 'Vav', 'Kankrej', 'Bhabhar', 'Diyodar', 'Suigam'],
    'Bharuch': ['Bharuch', 'Ankleshwar', 'Hansot', 'Vagra', 'Amod', 'Jambusar', 'Jhagadia', 'Valia', 'Netrang'],
    'Dahod': ['Dahod', 'Garbada', 'Dhanpur', 'Devgadh Baria', 'Limkheda', 'Singvad', 'Jhalod', 'Fatepura', 'Sanjeli'],
    'Dang': ['Ahwa', 'Waghai', 'Subir'],
    'Amreli': ['Amreli', 'Babra', 'Bagasara', 'Dhari', 'Jafrabad', 'Khambha', 'Kunkavav Vadia', 'Lathi', 'Lilia', 'Rajula', 'Savarkundla'],
    'Anand': ['Anand', 'Anklav', 'Borsad', 'Khambhat', 'Petlad', 'Sojitra', 'Tarapur', 'Umreth'],
    'Aravalli': ['Modasa', 'Malpur', 'Meghraj', 'Bayad', 'Dhansura', 'Bhiloda'],
    'Bhavnagar': ['Bhavnagar', 'Palitana', 'Sihor', 'Talaja', 'Mahuva', 'Vallabhipur', 'Umrala', 'Gariadhar', 'Ghogha', 'Jesar'],
    'Botad': ['Botad', 'Barvala', 'Gadhada', 'Ranpur'],
    'Chhota Udaipur': ['Chhota Udaipur', 'Bodeli', 'Sankheda', 'Jetpur Pavi', 'Kavant', 'Nasvadi'],
    'Devbhoomi Dwarka': ['Dwarka', 'Kalyanpur', 'Khambhalia', 'Bhanvad'],
    'Gir Somnath': ['Veraval', 'Talala', 'Sutrapada', 'Kodinar', 'Una', 'Gir Gadhada'],
    'Jamnagar': ['Jamnagar', 'Jodiya', 'Dhrol', 'Lalpur', 'Kalavad', 'Jamjodhpur'],
    'Junagadh': ['Junagadh', 'Junagadh City', 'Junagadh Rural', 'Bhesan', 'Visavadar', 'Mendarda', 'Vanthali', 'Keshod', 'Manavadar', 'Mangrol', 'Malia Hatina'],
    'Kheda': ['Nadiad', 'Kheda', 'Matar', 'Mehmedabad', 'Mahudha', 'Thasra', 'Kapadvanj', 'Kathlal', 'Galteshwar', 'Vaso'],
    'Kutch': ['Bhuj', 'Mandvi', 'Mundra', 'Anjar', 'Gandhidham', 'Bhachau', 'Rapar', 'Nakhatrana', 'Abdasa', 'Lakhpat'],
    'Mahisagar': ['Lunawada', 'Balasinor', 'Kadana', 'Khanpur', 'Santrampur', 'Virpur'],
    'Mehsana': ['Mehsana', 'Vadnagar', 'Becharaji', 'Kadi', 'Visnagar', 'Unjha', 'Vijapur', 'Kheralu', 'Satlasana', 'Jotana'],
    'Morbi': ['Morbi', 'Wankaner', 'Halvad', 'Tankara', 'Maliya'],
    'Navsari': ['Navsari', 'Navsari City', 'Navsari Rural', 'Jalalpore', 'Gandevi', 'Chikhli', 'Vansda', 'Khergam'],
    'Panchmahal': ['Godhra', 'Halol', 'Kalol', 'Goghamba', 'Ghoghamba', 'Jambughoda', 'Shehera', 'Morva Hadaf'],
    'Patan': ['Patan', 'Patan City', 'Patan Rural', 'Saraswati', 'Sidhpur', 'Chanasma', 'Harij', 'Sami', 'Shankheshwar', 'Radhanpur', 'Santalpur'],
    'Porbandar': ['Porbandar', 'Ranavav', 'Kutiyana'],
    'Rajkot': ['Rajkot', 'Lodhika', 'Kotda Sangani', 'Gondal', 'Jamkandorna', 'Upleta', 'Dhoraji', 'Jetpur', 'Jasdan'],
    'Sabarkantha': ['Himatnagar', 'Idar', 'Prantij', 'Talod', 'Khedbrahma', 'Vadali', 'Vijaynagar', 'Poshina'],
    'Surendranagar': ['Wadhwan', 'Surendranagar', 'Dhrangadhra', 'Dasada', 'Patdi', 'Chotila', 'Sayla', 'Muli', 'Limbdi', 'Chuda', 'Lakhtar', 'Thangadh'],
    'Tapi': ['Vyara', 'Songadh', 'Uchchhal', 'Nizar', 'Valod', 'Kukarmunda', 'Dolvan'],
}

def extract_taluka_name(text: str, district: str = '') -> Optional[str]:
    """Extract taluka name from text (e.g., 'BAVLA TALUKA', 'Bardoli', 'Choryasi')"""
    line_clean = text.strip()
    if not line_clean or len(line_clean) > 60:
        return None
    # Skip lines with metadata delimiters, colons or prices
    if any(c in line_clean for c in [':', '₹', '★', '●', '✦', '|', '/']):
        return None
    
    # 1. Pattern: "[Name] TALUKA"
    m = re.search(r'^([A-Za-z\s\(\)\-]+?)\s+TALUKA\b', line_clean, re.IGNORECASE)
    if m:
        t = m.group(1).strip()
        t = re.sub(r'\(.*?\)', '', t).strip()
        if t.upper().endswith(' CITY'):
            t = t[:-5].strip()
        t = t.title().strip()
        invalid_talukas = ['total', 'coverage', 'division', 'district', 'none inside', 'none in', 'official', 'administrative', 'traverses the', 'complete']
        if t.lower() not in invalid_talukas:
            return t
            
    # 2. Known district talukas exact match
    if district in DISTRICT_TALUKAS:
        for known_t in DISTRICT_TALUKAS[district]:
            if line_clean.lower() == known_t.lower() or line_clean.lower() == f"{known_t.lower()} taluka":
                res = known_t
                if res.upper().endswith(' CITY'):
                    res = res[:-5].strip()
                return res.title().strip()
                
    return None

def extract_district_name(district_title: str) -> str:
    """Extract district name from district title"""
    # Remove leading prefixes like Gujarat Tourism
    district = re.sub(r'^(?:Gujarat\s+Tourism\s+)', '', district_title, flags=re.IGNORECASE)
    # Remove common suffixes
    district = re.sub(r'\s+(District|Official|Travel|Guide|ML|Dataset|Directory).*$', '', district, flags=re.IGNORECASE)
    district = district.strip()

    # Normalize common variations - remove " City" suffix if it's a district name
    if district and district.endswith(' City'):
        district = district[:-5].strip()

    return district

def parse_gujarat_data(json_file: str) -> Dict[str, List[Dict]]:
    """Parse the Gujarat travel source data JSON"""
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    places = []
    hotels = []
    food_items = []
    
    for district_doc in data.get('district_documents', []):
        district_title = district_doc.get('district_title', '')
        district = extract_district_name(district_title)
        
        for page in district_doc.get('pages', []):
            text = page.get('text', '')
            lines = text.split('\n')
            
            current_taluka = None
            
            for line in lines:
                # Check for taluka header
                taluka_match = extract_taluka_name(line, district)
                if taluka_match:
                    current_taluka = taluka_match
                    continue
                
                # Try to parse as place
                place = parse_place_line(line, district, current_taluka)
                if place:
                    places.append(place)
                    continue
                
                # Try to parse as hotel
                hotel = parse_hotel_line(line, district, current_taluka)
                if hotel:
                    hotels.append(hotel)
                    continue
                
                # Try to parse as food
                food = parse_food_line(line, district, current_taluka)
                if food:
                    food_items.append(food)
    
    return {
        'places': places,
        'hotels': hotels,
        'food': food_items
    }

def import_to_database(parsed_data: Dict[str, List[Dict]], db_path: str):
    """Import parsed data into the database"""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # Ensure district column exists in all tables
    for tbl in ['places', 'hotels', 'food']:
        cursor.execute(f"PRAGMA table_info({tbl})")
        cols = [c[1] for c in cursor.fetchall()]
        if 'district' not in cols:
            cursor.execute(f"ALTER TABLE {tbl} ADD COLUMN district TEXT")
    
    # Clean previous unverified import records to avoid duplicate or dirty data
    cursor.execute('DELETE FROM places WHERE source_verified = 0')
    cursor.execute('DELETE FROM hotels WHERE source_verified = 0')
    cursor.execute('DELETE FROM food WHERE source_verified = 0')
    
    # Import places
    for place in parsed_data['places']:
        try:
            cursor.execute('''
                INSERT INTO places (name, city, district, state, latitude, longitude, description, category, rating, source_verified)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                place['name'],
                place['city'],
                place.get('district', place['city']),
                place['state'],
                place['latitude'],
                place['longitude'],
                place['description'],
                place['category'],
                place['rating'],
                place['source_verified']
            ))
        except sqlite3.IntegrityError:
            pass
    
    # Import hotels
    for hotel in parsed_data['hotels']:
        try:
            cursor.execute('''
                INSERT INTO hotels (name, city, district, state, latitude, longitude, rating, price_range, amenities, source_verified)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                hotel['name'],
                hotel['city'],
                hotel.get('district', hotel['city']),
                hotel['state'],
                hotel['latitude'],
                hotel['longitude'],
                hotel['rating'],
                hotel['price_range'],
                hotel['amenities'],
                hotel['source_verified']
            ))
        except sqlite3.IntegrityError:
            pass
    
    # Import food
    for food in parsed_data['food']:
        try:
            cursor.execute('''
                INSERT INTO food (name, city, district, state, cuisine_type, latitude, longitude, rating, price_range, source_verified)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                food['name'],
                food['city'],
                food.get('district', food['city']),
                food['state'],
                food['cuisine_type'],
                food['latitude'],
                food['longitude'],
                food['rating'],
                food['price_range'],
                food['source_verified']
            ))
        except sqlite3.IntegrityError:
            pass
    
    conn.commit()
    conn.close()
    
    print(f"Imported {len(parsed_data['places'])} places")
    print(f"Imported {len(parsed_data['hotels'])} hotels")
    print(f"Imported {len(parsed_data['food'])} food items")

if __name__ == '__main__':
    import os
    json_file = os.path.join(os.path.dirname(__file__), '..', 'gujarat_travel_source_data.json')
    db_path = os.path.join(os.path.dirname(__file__), 'travel.db')
    
    print("Parsing Gujarat travel data...")
    parsed_data = parse_gujarat_data(json_file)
    
    print("Importing to database...")
    import_to_database(parsed_data, db_path)
    
    print("Import completed successfully!")
