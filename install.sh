#!/bin/bash

echo "Installing AI-Powered Timetable Generator..."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3 from https://python.org"
    exit 1
fi

echo "Python found! Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "Error installing dependencies"
    exit 1
fi

echo
echo "✅ Installation complete!"
echo
echo "To run the application:"
echo "  streamlit run app.py"
echo
echo "Or run:"
echo "  python3 run.py"
echo
