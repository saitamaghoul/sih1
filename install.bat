@echo off
echo Installing AI-Powered Timetable Generator...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Python found! Installing dependencies...
echo.

REM Upgrade pip first
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies with pre-compiled wheels
echo Installing Streamlit...
pip install streamlit

echo Installing Pandas...
pip install pandas

echo Installing Plotly...
pip install plotly

if errorlevel 1 (
    echo.
    echo ⚠️  Some packages failed to install. Trying alternative method...
    echo.
    pip install --only-binary=all streamlit pandas plotly
)

echo.
echo ✅ Installation complete!
echo.
echo To run the application:
echo   streamlit run app.py
echo.
echo Or run with backend:
echo   streamlit run app_with_backend.py
echo.
pause
