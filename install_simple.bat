@echo off
echo Installing AI-Powered Timetable Generator (Simple Method)...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Python found! Installing dependencies one by one...
echo.

REM Upgrade pip first
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install each package individually with pre-compiled wheels
echo Installing Streamlit...
pip install --only-binary=all streamlit

echo Installing Pandas...
pip install --only-binary=all pandas

echo Installing Plotly...
pip install --only-binary=all plotly

echo.
echo ✅ Installation complete!
echo.
echo To run the application:
echo   streamlit run app.py
echo.
echo Or double-click run.py
echo.
pause
