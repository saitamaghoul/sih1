# AI-Powered Timetable Generator 📅✨

A stunning, production-ready Streamlit web application for generating intelligent timetables for schools and colleges.

## 🚀 Features

- **🤖 AI-Powered Scheduling**: Intelligent algorithms ensure conflict-free timetables
- **🎨 Modern UI/UX**: Beautiful, responsive design with gradient themes and emojis
- **📊 Visual Analytics**: Interactive charts showing faculty workload and subject distribution
- **💾 Backend Storage**: Save and retrieve timetables from SQLite database
- **⚡ Fast Generation**: Create complete timetables in seconds
- **📱 Responsive Design**: Works perfectly on desktop and mobile devices

## 🛠️ Installation

1. **Navigate to the sih folder**:
   ```bash
   cd sih
   ```

2. **Install dependencies**:
   ```bash
   install.bat
   ```

## 🎯 Usage

### Basic Version (No Backend)
```bash
streamlit run app.py
```

### Backend Version (With Database Storage)
```bash
streamlit run app_with_backend.py
```

## 🎨 Design Features

- **Gradient Themes**: Beautiful color schemes throughout the app
- **Emoji Icons**: Engaging visual elements (📚, 👩‍🏫, 🏫, 📅, ✨)
- **Interactive Charts**: Plotly visualizations for data insights
- **Responsive Layout**: Optimized for all screen sizes
- **Professional Styling**: Clean, modern interface with custom CSS

## 🧠 AI Logic

The application uses intelligent algorithms to:
- **Avoid Conflicts**: No overlapping classes or faculty assignments
- **Prevent Consecutive Classes**: Same subject won't appear in consecutive periods
- **Balance Workload**: Fair distribution of hours across faculty members
- **Optimize Distribution**: Even spread of subjects across the week

## 📊 Analytics Dashboard

- **Faculty Workload**: Bar chart showing hours per faculty member
- **Subject Distribution**: Pie chart of subject hours allocation
- **Timetable Statistics**: Key metrics and summary information
- **Export Options**: Multiple download formats for different needs

## 💾 Backend Features

- **SQLite Database**: Stores timetables, subjects, faculty
- **Save/Load**: Save generated timetables to database
- **Data Persistence**: Timetables survive app restarts
- **History**: View previously saved timetables

## 🎯 Key Components

- **TimetableGenerator Class**: Core AI logic for schedule generation
- **Interactive Sidebar**: Configuration panel with all input options
- **Main Dashboard**: Display area with charts and timetables
- **Backend Service**: SQLite database integration
- **Download System**: CSV export functionality
- **Responsive Design**: Mobile-friendly layout

## 🚀 Getting Started

1. **Install dependencies**: Run `install.bat`
2. **Choose your version**:
   - Basic: `streamlit run app.py`
   - With Backend: `streamlit run app_with_backend.py`
3. **Configure your timetable**:
   - Set number of classes, subjects, and periods per day
   - Select working days
   - Add subject details (name, faculty, hours per week)
   - Name your classes
4. **Generate and save**:
   - Click "Generate Timetable" button
   - View the generated timetable with analytics
   - Save to database (backend version)
   - Download in various formats

## 📁 Project Structure

```
sih/
├── app.py                    # Basic Streamlit app
├── app_with_backend.py       # Streamlit app with backend
├── backend_service.py        # SQLite backend service
├── requirements.txt          # Python dependencies
├── install.bat              # Installation script
├── README.md                # This file
└── timetable.db             # SQLite database (created automatically)
```

## 🎉 Ready to Use

This is a complete, production-ready application with no placeholders or TODOs. Simply run the installation script and start generating intelligent timetables for your educational institution!

---

**Built with ❤️ using Streamlit, Pandas, Plotly, and SQLite**
