Travel Planner – Your AI-Powered Travel Companion ✨
Welcome to Travel Planner, a smart, Machine Learning-based travel guide designed to help you discover the very best places to visit, cozy hotels to stay in, and delicious local food across every city in India!

🌟 Wonderful Features
🌍 Interactive 3D Globe – Explore the world with a gorgeous, smoothly animated globe powered by Three.js.

🔍 Smart City Search – Effortlessly look up your favorite cities like Ahmedabad, Mumbai, Delhi, and many more.

🏛️ Must-Visit Places – Uncover rich historical landmarks, popular tourist attractions, and serene nature spots.

🏨 Hotels Near You – Find top-rated hotels complete with pricing details and helpful amenities.

🍽️ Curated Food Spots – Satisfy your cravings with the best local eateries, cuisine types, and exact locations.

📍 Live Distance Calculator – Easily see how far each destination is from your current location.

🤖 Intelligent ML Recommendations – Enjoy personalized suggestions powered by Scikit-learn.

🎨 Sleek, Modern UI – Delight in a clean glassmorphism interface paired with silky-smooth animations.

📂 Project Structure
Plaintext
travel_planner/
├── backend/
│   └── app.py                 # Flask API server
├── frontend/
│   └── index.html             # Frontend with 3D globe
├── ml_model/
│   └── recommendation_model.py # ML recommendation engine
├── database/
│   └── init_db.py             # Database setup & sample data
└── requirements.txt           # Python dependencies
🚀 Quick & Easy Setup
1. Install Python Dependencies
Navigate to the project folder and install the required packages:

Bash
cd travel_planner
pip install -r requirements.txt
2. Initialize the Database
Set up your local database and load the starter data (featuring Ahmedabad and Mumbai):

Bash
cd database
python init_db.py
3. Start the Backend Server
Launch the Flask server, which will run locally on port 5000:

Bash
cd backend
python app.py
4. Launch the Frontend
Simply open frontend/index.html in your favorite web browser to begin your journey!

🧭 How to Use
Search for a City – Type a city name into the search bar (for example, "Ahmedabad").

Watch the Magic Happen – Sit back as the 3D globe smoothly rotates and zooms right into your chosen destination.

Explore Recommendations – Browse curated lists of attractions, hotels, and restaurants in the side panel.

Share Your Location – Click the "Use My Location" button to pinpoint where you are.

Check Distances – Instantly view the distance from your current spot to any recommended place.

🔌 API Endpoints
GET /api/search?query={city} – Search for cities and destinations

GET /api/places/{city} – Fetch all places, hotels, and food spots for a specific city

POST /api/recommend – Generate tailored, ML-powered travel recommendations

POST /api/route – Calculate the travel distance between locations

🛠️ Built With Love Using
Backend: Python, Flask

Frontend: HTML, CSS, JavaScript, Three.js

Machine Learning: Scikit-learn, Pandas, NumPy

Database: SQLite

Styling: Tailwind CSS

🌱 Exciting Future Enhancements
Live, real-time data integration via external travel APIs

Local weather forecasts for your travel dates

Community reviews and user ratings

Seamless hotel and experience booking

Multi-city itinerary planning

Deeper personalization using advanced ML user preference models

📝 Friendly Notes
The current version includes pre-loaded sample data for Ahmedabad and Mumbai.

Globe coordinates are approximate mappings for major Indian cities.

The ML recommendation engine is currently a foundational prototype with plenty of room to grow and improve!

📄 License
This project is lovingly created for educational purposes. Happy travels! ✈️💖
