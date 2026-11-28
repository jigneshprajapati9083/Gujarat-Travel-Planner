import sqlite3
import json
import os

def init_database():
    db_path = os.path.join(os.path.dirname(__file__), 'travel.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create tables with district column
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS places (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            city TEXT NOT NULL,
            district TEXT,
            state TEXT NOT NULL,
            latitude REAL,
            longitude REAL,
            description TEXT,
            category TEXT,
            rating REAL,
            source_verified INTEGER DEFAULT 0
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS hotels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            city TEXT NOT NULL,
            district TEXT,
            state TEXT NOT NULL,
            latitude REAL,
            longitude REAL,
            rating REAL,
            price_range TEXT,
            amenities TEXT,
            source_verified INTEGER DEFAULT 0
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS food (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            city TEXT NOT NULL,
            district TEXT,
            state TEXT NOT NULL,
            cuisine_type TEXT,
            latitude REAL,
            longitude REAL,
            rating REAL,
            price_range TEXT,
            source_verified INTEGER DEFAULT 0
        )
    ''')

    # Ensure district column exists if tables were previously created without it
    for tbl in ['places', 'hotels', 'food']:
        cursor.execute(f"PRAGMA table_info({tbl})")
        cols = [c[1] for c in cursor.fetchall()]
        if 'district' not in cols:
            cursor.execute(f"ALTER TABLE {tbl} ADD COLUMN district TEXT")
    
    # Clean previous verified sample data so re-initialization is idempotent
    cursor.execute('DELETE FROM places WHERE source_verified = 1')
    cursor.execute('DELETE FROM hotels WHERE source_verified = 1')
    cursor.execute('DELETE FROM food WHERE source_verified = 1')
    
    # Insert sample data for Ahmedabad (Adalaj Stepwell moved to Gandhinagar)
    ahmedabad_places = [
        ('Sabarmati Ashram', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0522, 72.6030, 
         'Historic residence of Mahatma Gandhi on the banks of Sabarmati River', 'Historical', 4.8),
        ('Kankaria Lake', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0168, 72.5966,
         'Artificial lake built in 15th century with entertainment facilities', 'Nature', 4.6),
        ('Hutheesing Jain Temple', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0410, 72.5910,
         'Elaborately carved 19th-century white marble Jain temple', 'Religious', 4.6),
        ('Sidi Saiyyed Mosque', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0250, 72.5800,
         'Famous for its intricate stone lattice work', 'Religious', 4.5),
        ('Jama Masjid', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0254, 72.5814,
         'One of the most beautiful mosques in India built in 1424', 'Religious', 4.6),
        ('Science City', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0700, 72.5400,
         'Science museum and entertainment park', 'Educational', 4.4),
        ('Law Garden', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0300, 72.5600,
         'Famous for handicraft market and evening walks', 'Nature', 4.3),
        ('Bhadra Fort', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0250, 72.5750,
         'Historic fort built in 1411 by Ahmed Shah', 'Historical', 4.4)
    ]
    
    cursor.executemany('''
        INSERT INTO places (name, city, district, state, latitude, longitude, description, category, rating, source_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', ahmedabad_places)
    
    ahmedabad_hotels = [
        ('Hyatt Regency', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0300, 72.5800, 4.7, '₹₹₹', 'Pool, Spa, WiFi, Restaurant, Gym'),
        ('Novotel Ahmedabad', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0250, 72.5700, 4.5, '₹₹', 'Restaurant, WiFi, Parking, Bar'),
        ('The Fern', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0350, 72.5900, 4.4, '₹₹', 'Business Center, WiFi, Restaurant'),
        ('Courtyard by Marriott', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0400, 72.6000, 4.6, '₹₹₹', 'Pool, Spa, Gym, Restaurant'),
        ('Holiday Inn', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0200, 72.5650, 4.3, '₹₹', 'WiFi, Restaurant, Parking'),
        ('Taj Skyline', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0450, 72.5850, 4.8, '₹₹₹₹', 'Luxury, Pool, Spa, Fine Dining'),
        ('Radisson Blu', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0500, 72.5950, 4.5, '₹₹₹', 'Pool, Gym, WiFi, Restaurant'),
        ('Lemon Tree Premier', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 23.0280, 72.5750, 4.2, '₹₹', 'WiFi, Restaurant, Bar')
    ]
    
    cursor.executemany('''
        INSERT INTO hotels (name, city, district, state, latitude, longitude, rating, price_range, amenities, source_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', ahmedabad_hotels)
    
    ahmedabad_food = [
        ('Agashiye', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 'Gujarati Thali', 23.0270, 72.5820, 4.9, '₹₹₹'),
        ('Vishalla', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 'Traditional Gujarati', 23.0350, 72.5950, 4.6, '₹₹'),
        ('Patang Hotel', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 'Multi-cuisine', 23.0200, 72.5700, 4.3, '₹'),
        ('Gordhan Thal', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 'Gujarati Thali', 23.0320, 72.5780, 4.7, '₹₹'),
        ('Havmor Restaurant', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 'North Indian, Ice Cream', 23.0400, 72.5900, 4.4, '₹'),
        ('Swapna Shashi', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 'Gujarati Snacks', 23.0280, 72.5750, 4.5, '₹'),
        ('Rajwadu', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 'Traditional Gujarati', 23.0380, 72.5920, 4.6, '₹₹'),
        ('Pakwan', 'Ahmedabad', 'Ahmedabad', 'Gujarat', 'Gujarati Thali', 23.0220, 72.5720, 4.4, '₹')
    ]
    
    cursor.executemany('''
        INSERT INTO food (name, city, district, state, cuisine_type, latitude, longitude, rating, price_range, source_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', ahmedabad_food)
    
    # Insert verified sample data for Gandhinagar
    gandhinagar_places = [
        ('Akshardham Temple', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.2346, 72.6738,
         'Grand pink sandstone complex with light-water show and spiritual exhibitions', 'Religious', 4.9),
        ('Adalaj Stepwell (Rudabai Vav)', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.1679, 72.5836,
         '15th-century Solanki subterranean carved architecture', 'Historical', 4.8),
        ('Dandi Kutir (Mahatma Mandir)', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.2263, 72.6372,
         'Experiential salt-mound museum on Mahatma Gandhi philosophy', 'Historical', 4.7),
        ('Indroda Dinosaur & Nature Park', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.1950, 72.6450,
         'Fossil park, botanical reserve, and zoo on Sabarmati banks', 'Wildlife', 4.6),
        ('Trimandir (Adalaj)', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.1812, 72.5694,
         'Tri-sectarian spiritual temple unifying Jain, Shiva, and Vaishnav streams', 'Religious', 4.7),
        ('Puneet Van & Sarita Udyan', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.2180, 72.6510,
         'Astrological botanical garden and riverfront deer park', 'Nature', 4.4),
        ('Sant Sarovar Dam', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.2420, 72.6680,
         'Sabarmati river barrage for sunsets and birding', 'Nature', 4.2)
    ]
    
    cursor.executemany('''
        INSERT INTO places (name, city, district, state, latitude, longitude, description, category, rating, source_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', gandhinagar_places)
    
    gandhinagar_hotels = [
        ('The Leela Gandhinagar', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.2300, 72.6400, 4.8, '₹₹₹₹', 'Luxury, Spa, Dining, WiFi, Pool'),
        ('Fortune Inn Haveli', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.2200, 72.6500, 4.3, '₹₹₹', 'Restaurant, WiFi, Gym, Business Center'),
        ('Hotel Pathikashram', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 23.2100, 72.6300, 3.9, '₹₹', 'Budget, AC Rooms, Restaurant, Parking')
    ]
    
    cursor.executemany('''
        INSERT INTO hotels (name, city, district, state, latitude, longitude, rating, price_range, amenities, source_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', gandhinagar_hotels)
    
    gandhinagar_food = [
        ('Premvati Food Court (Akshardham)', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 'Gujarati Snacks & Thali', 23.2340, 72.6730, 4.7, '₹₹'),
        ('Sector 11 Food Street', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 'Street Food, Farsan', 23.2250, 72.6420, 4.5, '₹'),
        ('Sector 21 Khau Galli', 'Gandhinagar', 'Gandhinagar', 'Gujarat', 'Khaman, Khandvi, Methi Gota', 23.2380, 72.6510, 4.6, '₹')
    ]
    
    cursor.executemany('''
        INSERT INTO food (name, city, district, state, cuisine_type, latitude, longitude, rating, price_range, source_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', gandhinagar_food)
    
    # Insert sample data for Mumbai
    mumbai_places = [
        ('Gateway of India', 'Mumbai', 'Mumbai', 'Maharashtra', 18.9220, 72.8347,
         'Iconic monument overlooking the Arabian Sea', 'Historical', 4.7),
        ('Marine Drive', 'Mumbai', 'Mumbai', 'Maharashtra', 18.9447, 72.8258,
         'Scenic promenade along the coast', 'Nature', 4.6),
        ('Elephanta Caves', 'Mumbai', 'Mumbai', 'Maharashtra', 18.9659, 72.9314,
         'UNESCO World Heritage Site with rock-cut temples', 'Historical', 4.5)
    ]
    
    cursor.executemany('''
        INSERT INTO places (name, city, district, state, latitude, longitude, description, category, rating, source_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', mumbai_places)
    
    mumbai_hotels = [
        ('Taj Mahal Palace', 'Mumbai', 'Mumbai', 'Maharashtra', 18.9218, 72.8332, 4.9, '₹₹₹₹', 'Luxury, Heritage, Spa, Fine Dining'),
        ('Oberoi Trident', 'Mumbai', 'Mumbai', 'Maharashtra', 18.9430, 72.8250, 4.7, '₹₹₹₹', 'Luxury, Pool, Spa, Restaurant')
    ]
    
    cursor.executemany('''
        INSERT INTO hotels (name, city, district, state, latitude, longitude, rating, price_range, amenities, source_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', mumbai_hotels)
    
    mumbai_food = [
        ('Britannia & Co', 'Mumbai', 'Mumbai', 'Maharashtra', 'Parsi Cuisine', 18.9300, 72.8300, 4.8, '₹₹'),
        ('Cafe Leopold', 'Mumbai', 'Mumbai', 'Maharashtra', 'Continental, Indian', 18.9350, 72.8280, 4.3, '₹₹')
    ]
    
    cursor.executemany('''
        INSERT INTO food (name, city, district, state, cuisine_type, latitude, longitude, rating, price_range, source_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', mumbai_food)
    
    conn.commit()

    # Automatically import full Gujarat dataset if available and not yet loaded
    cursor.execute('SELECT COUNT(*) FROM places WHERE source_verified = 0')
    unverified_count = cursor.fetchone()[0]
    conn.close()

    json_source = os.path.join(os.path.dirname(__file__), '..', 'gujarat_travel_source_data.json')
    if unverified_count == 0 and os.path.exists(json_source):
        print('Importing Gujarat source data into database...')
        try:
            from import_gujarat_data import parse_gujarat_data, import_to_database
            parsed = parse_gujarat_data(json_source)
            import_to_database(parsed, db_path)
        except Exception as e:
            print(f'Note: Could not auto-import JSON dataset: {e}')
    
    print('Database initialized successfully with sample data and district support!')

if __name__ == '__main__':
    init_database()
