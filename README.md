# 🌍 Travel Planner – AI-Powered Travel Companion

An intelligent, Machine Learning-based Travel Planner designed to help you discover the best places, hotels, and food recommendations across cities in India.

Explore new destinations, discover amazing attractions, find nearby hotels, and enjoy personalized travel recommendations — all in one beautiful and interactive platform!

## ✨ Features

- 🌍 **Interactive 3D Globe** – Explore a beautiful, animated 3D globe powered by Three.js.
- 🔍 **Smart City Search** – Search for any city in India, including Ahmedabad, Mumbai, Delhi, and many more.
- 🏛️ **Best Places to Visit** – Discover historical landmarks, popular tourist attractions, and beautiful nature spots.
- 🏨 **Hotels Near You** – Find recommended hotels with ratings, prices, and available amenities.
- 🍽️ **Food Recommendations** – Explore popular restaurants and food destinations with cuisine types and locations.
- 📍 **Distance Calculator** – Calculate the distance between your current location and recommended destinations.
- 🤖 **Machine Learning-Based Recommendations** – Get intelligent travel recommendations powered by Scikit-learn.
- 🎨 **Beautiful User Interface** – Enjoy a modern glassmorphism design with smooth animations and an interactive experience.

## 📁 Project Structure

```text
travel_planner/
│
├── backend/
│   └── app.py                  # Flask API server
│
├── frontend/
│   └── index.html              # Frontend with interactive 3D globe
│
├── ml_model/
│   └── recommendation_model.py # Machine Learning recommendation models
│
├── database/
│   └── init_db.py              # Database initialization
│
└── requirements.txt            # Python dependencies
```

## 🚀 Installation & Setup

Follow these simple steps to install and run the Travel Planner project on your local machine.

### 1. Install Python Dependencies

Open your terminal or command prompt and navigate to the project directory.

```bash
cd travel_planner
pip install -r requirements.txt
```

### 2. Initialize the Database

Navigate to the database directory and run the initialization script.

```bash
cd database
python init_db.py
```

This will initialize the database and insert sample travel data for Ahmedabad and Mumbai.

### 3. Start the Backend Server

Navigate to the backend directory and start the Flask server.

```bash
cd backend
python app.py
```

The backend server will start running on port `5000`.

### 4. Open the Frontend

Open the `frontend/index.html` file in your preferred web browser to access the Travel Planner application.

## 💡 How to Use

1. **Search for a City** – Enter a city name in the search box (for example, "Ahmedabad").
2. **Explore the Globe** – Watch the 3D globe automatically rotate and smoothly zoom in on your selected city.
3. **View Recommendations** – Explore recommended tourist attractions, hotels, and food destinations in the right-side panel.
4. **Use Your Location** – Click the "Use My Location" button to set your current location.
5. **Check Distances** – View the calculated distances between your current location and recommended destinations.

## 🔗 API Endpoints

The backend provides the following API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/search?query={city}` | Search for places by city name |
| GET | `/api/places/{city}` | Retrieve city information, including places, hotels, and food recommendations |
| POST | `/api/recommend` | Generate Machine Learning-based recommendations |
| POST | `/api/route` | Calculate route distances |

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **Python** | Backend development |
| **Flask** | REST API development |
| **HTML** | Frontend structure |
| **CSS** | User interface styling |
| **JavaScript** | Interactive functionality |
| **Three.js** | 3D globe visualization |
| **Scikit-learn** | Machine Learning recommendations |
| **Pandas** | Data processing and analysis |
| **NumPy** | Numerical computations |
| **SQLite** | Database management |
| **Tailwind CSS** | Modern and responsive styling |

## 🔮 Future Enhancements

We aim to make the Travel Planner even smarter and more useful by introducing the following features:

- 🌐 Real-time travel information through external APIs.
- 🌦️ Weather forecasts and weather-based travel suggestions.
- ⭐ User reviews, ratings, and feedback.
- 🎟️ Hotel and travel booking integration.
- 🗺️ Multi-city trip planning and itinerary generation.
- 🤖 Advanced Machine Learning features for personalized recommendations.
- ❤️ User preferences and personalized travel experiences.
- 📱 Improved mobile responsiveness and user experience.

## 📝 Notes

- The current version includes sample travel data for Ahmedabad and Mumbai.
- Globe coordinates are approximate for major cities across India.
- The current Machine Learning models use basic recommendation techniques and can be further improved.
- Additional cities and real-time travel information can be integrated in future versions.

## 📜 License

This project has been developed for educational purposes as part of a learning and development initiative.

Feel free to explore the project, learn from its implementation, and build upon its features.

---

**Made with ❤️ for travel lovers and explorers!**

🌍 *Discover. Explore. Travel. Repeat.*
