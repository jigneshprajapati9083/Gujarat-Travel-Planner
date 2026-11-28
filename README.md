# Travel Planner - AI-Powered Travel Companion

एक Machine Learning based Travel Planner जो आपको India के हर city में best places, hotels, और food recommend करता है।

## Features

- 🌍 **Interactive 3D Globe** - Three.js के साथ beautiful animated globe
- 🔍 **Smart Search** - कोई भी city search करें (Ahmedabad, Mumbai, Delhi, etc.)
- 🏛️ **Best Places** - Historical places, tourist attractions, nature spots
- 🏨 **Hotels Near You** - Best hotels with ratings, prices, and amenities
- 🍽️ **Food Recommendations** - Best food places with cuisine type and location
- 📍 **Distance Calculator** - आपके location से distance calculate करें
- 🤖 **ML Based** - Scikit-learn के साथ intelligent recommendations
- 🎨 **Beautiful UI** - Glass morphism design with smooth animations

## Project Structure

```
travel_planner/
├── backend/
│   └── app.py              # Flask API server
├── frontend/
│   └── index.html          # Frontend with 3D globe
├── ml_model/
│   └── recommendation_model.py  # ML models
├── database/
│   └── init_db.py          # Database initialization
└── requirements.txt        # Python dependencies
```

## Installation

### 1. Install Python Dependencies

```bash
cd travel_planner
pip install -r requirements.txt
```

### 2. Initialize Database

```bash
cd database
python init_db.py
```

यह database को initialize करेगा और sample data add करेगा (Ahmedabad, Mumbai).

### 3. Start Backend Server

```bash
cd backend
python app.py
```

Server port 5000 पर run होगा।

### 4. Open Frontend

`frontend/index.html` file को browser में open करें।

## How to Use

1. **Search City** - Search box में city name type करें (e.g., "Ahmedabad")
2. **Watch Globe** - Globe automatically rotate करेगा और city पर zoom होगा
3. **View Results** - Right side panel में places, hotels, और food दिखेगा
4. **Use Location** - "Use My Location" button से अपना location set करें
5. **See Distance** - आपके location से places की distance दिखेगी

## API Endpoints

- `GET /api/search?query={city}` - Search places
- `GET /api/places/{city}` - Get city data (places, hotels, food)
- `POST /api/recommend` - Get ML-based recommendations
- `POST /api/route` - Calculate route distance

## Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML, CSS, JavaScript, Three.js
- **ML**: Scikit-learn, Pandas, NumPy
- **Database**: SQLite
- **Styling**: Tailwind CSS

## Future Enhancements

- Real-time data from APIs
- Weather integration
- User reviews and ratings
- Booking integration
- Trip planning with multiple cities
- More ML features (user preferences, personalized recommendations)

## Notes

- Current version में sample data है Ahmedabad और Mumbai के लिए
- Globe coordinates approximate हैं India के major cities के लिए
- ML models currently basic हैं, और improvement की जरूरत है

## License

This project is for educational purposes.
