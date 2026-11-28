# Travel Planner - चलाने के तरीके

## प्रोजेक्ट कैसे चलाएं

### तरीका 1: Automatic (Recommended)

1. `run.bat` file पर double-click करें
2. यह automatically सब कुछ करेगा:
   - Dependencies install करेगा
   - Database initialize करेगा
   - Backend server start करेगा

### तरीका 2: Manual

**Step 1: Dependencies Install करें**
```bash
pip install -r requirements.txt
```

**Step 2: Database Initialize करें**
```bash
cd database
python init_db.py
cd ..
```

**Step 3: Backend Server Start करें**
```bash
cd backend
python app.py
```

**Step 4: Frontend Open करें**
- `frontend/index.html` file को browser में open करें
- या double-click करें

## प्रोजेक्ट कैसे काम करता है

1. **Backend Server** - Flask server port 5000 पर run होता है
2. **Frontend** - Browser में Three.js globe दिखता है
3. **Database** - SQLite database में places, hotels, food का data है
4. **ML Model** - Scikit-learn से recommendations होती हैं

## कैसे Use करें

1. Browser में `index.html` open करें
2. Globe के नीचे search box में city name type करें (जैसे: "Ahmedabad")
3. Enter दबाएं
4. Globe rotate करेगा और city पर zoom होगा
5. Right side में results दिखेंगे:
   - 🏛️ Best Places to Visit
   - 🏨 Best Hotels
   - 🍽️ Best Food
6. "Use My Location" button से अपना location set करें
7. Distance automatically calculate होगी

## Available Cities

Current version में यह cities available हैं:
- Ahmedabad (अहमदाबाद)
- Mumbai (मुंबई)

और cities आप database में add कर सकते हैं।

## अगर Error आए

### Python not found
- Python install करें: https://python.org/downloads/
- Install करते समय "Add to PATH" check करें

### Port 5000 already in use
- `app.py` में port change करें (line end में)
- या port 5000 use करने वाला program close करें

### Database error
- `database` folder में जाएं
- `travel.db` file delete करें
- फिर से `python init_db.py` run करें

## Next Steps

जब आप और features add करना चाहें, तो बताएं:
- और cities का data
- Weather integration
- User reviews
- Hotel booking
- Trip planning
