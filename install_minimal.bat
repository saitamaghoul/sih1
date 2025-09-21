@echo off
echo Installing AI-Powered Timetable Generator (Minimal Dependencies)...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Python found! Installing minimal dependencies...
echo.

REM Install only essential packages
echo Installing Streamlit...
pip install streamlit

echo Installing basic data handling...
pip install numpy

echo.
echo ✅ Minimal installation complete!
echo.
echo Note: Some features may be limited without pandas and plotly
echo To install full features, run install_simple.bat
echo.
echo To run the application:
echo   streamlit run app.py
echo.
pause
