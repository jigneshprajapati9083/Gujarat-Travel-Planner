@echo off
echo ========================================
echo Travel Planner - Setup and Run
echo ========================================
echo.

echo [1/3] Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error installing dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo [2/3] Initializing database...
cd database
python init_db.py
if errorlevel 1 (
    echo Error initializing database
    pause
    exit /b 1
)
cd ..
echo Database initialized successfully!
echo.

echo [3/3] Starting backend server...
echo Backend server will run on http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
cd backend
python app.py
pause
