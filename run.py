#!/usr/bin/env python3
"""
Quick launcher script for the AI-Powered Timetable Generator
"""

import subprocess
import sys
import os

def main():
    """Launch the Streamlit application"""
    
    # Check if we're in the right directory
    if not os.path.exists('app.py'):
        print("❌ Error: app.py not found!")
        print("Please make sure you're in the 'sih' directory")
        sys.exit(1)
    
    # Check if requirements are installed
    try:
        import streamlit
        import pandas
        import plotly
        print("✅ All dependencies are installed!")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)
    
    print("🚀 Starting AI-Powered Timetable Generator...")
    print("📅 Opening in your default browser...")
    print("🔄 Press Ctrl+C to stop the application")
    print("-" * 50)
    
    # Launch Streamlit
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error launching application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
