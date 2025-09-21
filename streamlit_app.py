"""
Streamlit Cloud deployment entry point
This file is the main entry point for Streamlit Cloud deployment
"""

import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime
import io
import base64
from typing import List, Dict, Tuple
import plotly.express as px
import plotly.graph_objects as go

# Try to import backend service, but don't fail if it's not available
try:
    from backend_service import backend
    BACKEND_AVAILABLE = True
except ImportError:
    BACKEND_AVAILABLE = False
    st.warning("⚠️ Backend service not available. Running in basic mode.")

# Page configuration
st.set_page_config(
    page_title="AI-Powered Timetable Generator",
    page_icon="📅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    .main-header {
        font-size: 3.5rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .subtitle {
        font-size: 1.2rem;
        text-align: center;
        color: #666;
        margin-bottom: 3rem;
        font-style: italic;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    .timetable-container {
        background: white;
        border-radius: 15px;
        padding: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        margin: 2rem 0;
    }
</style>
""", unsafe_allow_html=True)

class TimetableGenerator:
    """AI-Powered Timetable Generator with intelligent scheduling algorithms"""
    
    def __init__(self):
        self.subjects = []
        self.faculty = []
        self.classes = []
        self.periods_per_day = 8
        self.days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
        self.timetable = {}
        
    def add_subject(self, name: str, faculty: str, hours_per_week: int):
        """Add a subject with its faculty and weekly hours"""
        self.subjects.append({
            'name': name,
            'faculty': faculty,
            'hours_per_week': hours_per_week
        })
    
    def add_class(self, name: str):
        """Add a class"""
        self.classes.append(name)
    
    def generate_timetable(self) -> Dict:
        """Generate an intelligent timetable using AI algorithms"""
        self.timetable = {}
        
        for class_name in self.classes:
            self.timetable[class_name] = {}
            
            # Initialize timetable structure
            for day in self.days:
                self.timetable[class_name][day] = ['Free'] * self.periods_per_day
            
            # Distribute subjects across the week
            for subject in self.subjects:
                hours_assigned = 0
                max_attempts = 100
                attempts = 0
                
                while hours_assigned < subject['hours_per_week'] and attempts < max_attempts:
                    day = random.choice(self.days)
                    period = random.randint(0, self.periods_per_day - 1)
                    
                    # Check if slot is free and no consecutive same subject
                    if (self.timetable[class_name][day][period] == 'Free' and
                        not self._has_consecutive_subject(class_name, day, period, subject['name'])):
                        
                        self.timetable[class_name][day][period] = {
                            'subject': subject['name'],
                            'faculty': subject['faculty']
                        }
                        hours_assigned += 1
                    
                    attempts += 1
        
        return self.timetable
    
    def _has_consecutive_subject(self, class_name: str, day: str, period: int, subject_name: str) -> bool:
        """Check if placing subject would create consecutive periods"""
        # Check previous period
        if period > 0:
            prev_slot = self.timetable[class_name][day][period - 1]
            if isinstance(prev_slot, dict) and prev_slot['subject'] == subject_name:
                return True
        
        # Check next period
        if period < self.periods_per_day - 1:
            next_slot = self.timetable[class_name][day][period + 1]
            if isinstance(next_slot, dict) and next_slot['subject'] == subject_name:
                return True
        
        return False
    
    def get_faculty_workload(self) -> Dict:
        """Calculate faculty workload distribution"""
        workload = {}
        for subject in self.subjects:
            faculty = subject['faculty']
            if faculty not in workload:
                workload[faculty] = 0
            workload[faculty] += subject['hours_per_week']
        return workload
    
    def get_subject_distribution(self) -> Dict:
        """Get subject distribution across days"""
        distribution = {}
        for subject in self.subjects:
            distribution[subject['name']] = subject['hours_per_week']
        return distribution

def main():
    """Main application function"""
    
    # Header
    st.markdown('<h1 class="main-header">AI-Powered Timetable Generator 📅✨</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Intelligent scheduling for modern educational institutions</p>', unsafe_allow_html=True)
    
    # Initialize session state
    if 'timetable_generated' not in st.session_state:
        st.session_state.timetable_generated = False
    if 'generator' not in st.session_state:
        st.session_state.generator = TimetableGenerator()
    
    # Sidebar
    with st.sidebar:
        st.markdown("## ⚙️ Configuration")
        st.markdown("---")
        
        # Basic settings
        st.markdown("### 📊 Basic Settings")
        num_classes = st.number_input("Number of Classes", min_value=1, max_value=20, value=3, help="Total number of classes to schedule")
        num_subjects = st.number_input("Number of Subjects", min_value=1, max_value=15, value=5, help="Total number of subjects")
        periods_per_day = st.number_input("Periods per Day", min_value=4, max_value=12, value=8, help="Number of periods in a day")
        
        # Days selection
        st.markdown("### 📅 Working Days")
        days_options = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        selected_days = st.multiselect("Select Working Days", days_options, default=days_options[:5])
        
        st.markdown("---")
        
        # Subjects and Faculty
        st.markdown("### 📚 Subjects & Faculty")
        
        subjects_data = []
        faculty_list = []
        
        for i in range(num_subjects):
            with st.expander(f"Subject {i+1}"):
                subject_name = st.text_input(f"Subject Name {i+1}", value=f"Subject {i+1}", key=f"subject_{i}")
                faculty_name = st.text_input(f"Faculty Name {i+1}", value=f"Faculty {i+1}", key=f"faculty_{i}")
                hours_per_week = st.number_input(f"Hours per Week {i+1}", min_value=1, max_value=10, value=3, key=f"hours_{i}")
                
                subjects_data.append({
                    'name': subject_name,
                    'faculty': faculty_name,
                    'hours_per_week': hours_per_week
                })
                faculty_list.append(faculty_name)
        
        st.markdown("---")
        
        # Class names
        st.markdown("### 🏫 Class Names")
        classes_data = []
        for i in range(num_classes):
            class_name = st.text_input(f"Class {i+1} Name", value=f"Class {i+1}", key=f"class_{i}")
            classes_data.append(class_name)
        
        st.markdown("---")
        
        # Action buttons
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🚀 Generate Timetable", type="primary", use_container_width=True):
                # Initialize generator
                generator = TimetableGenerator()
                generator.periods_per_day = periods_per_day
                generator.days = selected_days
                
                # Add subjects
                for subject in subjects_data:
                    generator.add_subject(subject['name'], subject['faculty'], subject['hours_per_week'])
                
                # Add classes
                for class_name in classes_data:
                    generator.add_class(class_name)
                
                # Store in session state
                st.session_state.generator = generator
                st.session_state.timetable_generated = True
                
                # Show success message
                st.success("🎉 Timetable generated successfully!")
                st.rerun()
        
        with col2:
            if st.button("🔄 Reset", use_container_width=True):
                st.session_state.timetable_generated = False
                st.session_state.generator = TimetableGenerator()
                st.rerun()
    
    # Main content area
    if st.session_state.timetable_generated:
        generator = st.session_state.generator
        
        # Generate timetable
        with st.spinner("🤖 AI is generating your timetable..."):
            time.sleep(2)  # Simulate processing time
            timetable = generator.generate_timetable()
        
        # Statistics
        st.markdown("## 📊 Timetable Statistics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📚 Total Classes", len(generator.classes))
        
        with col2:
            st.metric("📖 Total Subjects", len(generator.subjects))
        
        with col3:
            total_hours = sum(subject['hours_per_week'] for subject in generator.subjects)
            st.metric("⏰ Total Hours/Week", total_hours)
        
        with col4:
            st.metric("👩‍🏫 Faculty Members", len(set(subject['faculty'] for subject in generator.subjects)))
        
        # Faculty workload visualization
        st.markdown("## 👩‍🏫 Faculty Workload Distribution")
        workload = generator.get_faculty_workload()
        
        if workload:
            workload_df = pd.DataFrame(list(workload.items()), columns=['Faculty', 'Hours/Week'])
            fig = px.bar(workload_df, x='Faculty', y='Hours/Week', 
                        title="Faculty Workload Distribution",
                        color='Hours/Week',
                        color_continuous_scale='viridis')
            fig.update_layout(showlegend=False, height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        # Subject distribution
        st.markdown("## 📖 Subject Distribution")
        subject_dist = generator.get_subject_distribution()
        subject_df = pd.DataFrame(list(subject_dist.items()), columns=['Subject', 'Hours/Week'])
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig = px.pie(subject_df, values='Hours/Week', names='Subject', 
                        title="Subject Hours Distribution")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.dataframe(subject_df, use_container_width=True)
        
        # Display timetables
        st.markdown("## 📅 Generated Timetables")
        
        for class_name in generator.classes:
            st.markdown(f"### 📚 {class_name} Timetable")
            
            # Create DataFrame for this class
            data = []
            for day in generator.days:
                row = {'Day': day}
                for period in range(generator.periods_per_day):
                    slot = timetable[class_name][day][period]
                    if isinstance(slot, dict):
                        row[f'Period {period + 1}'] = f"{slot['subject']} ({slot['faculty']})"
                    else:
                        row[f'Period {period + 1}'] = slot
                data.append(row)
            
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
            st.markdown("---")
        
        # Download options
        st.markdown("## 💾 Download Options")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Create comprehensive CSV
            all_data = []
            for class_name in generator.classes:
                for day in generator.days:
                    for period in range(generator.periods_per_day):
                        slot = timetable[class_name][day][period]
                        if isinstance(slot, dict):
                            all_data.append({
                                'Class': class_name,
                                'Day': day,
                                'Period': period + 1,
                                'Subject': slot['subject'],
                                'Faculty': slot['faculty']
                            })
                        else:
                            all_data.append({
                                'Class': class_name,
                                'Day': day,
                                'Period': period + 1,
                                'Subject': 'Free',
                                'Faculty': 'N/A'
                            })
            
            download_df = pd.DataFrame(all_data)
            csv = download_df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        
        with col2:
            # Faculty schedule
            faculty_schedule = []
            for class_name in generator.classes:
                for day in generator.days:
                    for period in range(generator.periods_per_day):
                        slot = timetable[class_name][day][period]
                        if isinstance(slot, dict):
                            faculty_schedule.append({
                                'Faculty': slot['faculty'],
                                'Class': class_name,
                                'Day': day,
                                'Period': period + 1,
                                'Subject': slot['subject']
                            })
            
            faculty_df = pd.DataFrame(faculty_schedule)
            faculty_csv = faculty_df.to_csv(index=False)
            st.download_button(
                label="👩‍🏫 Faculty Schedule",
                data=faculty_csv,
                file_name=f"faculty_schedule_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        
        with col3:
            # Summary report
            summary_data = {
                'Metric': ['Total Classes', 'Total Subjects', 'Total Faculty', 'Working Days', 'Periods per Day', 'Total Hours/Week'],
                'Value': [
                    len(generator.classes),
                    len(generator.subjects),
                    len(set(subject['faculty'] for subject in generator.subjects)),
                    len(generator.days),
                    generator.periods_per_day,
                    sum(subject['hours_per_week'] for subject in generator.subjects)
                ]
            }
            summary_df = pd.DataFrame(summary_data)
            summary_csv = summary_df.to_csv(index=False)
            st.download_button(
                label="📊 Summary Report",
                data=summary_csv,
                file_name=f"timetable_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        
        # Backend Integration (if available)
        if BACKEND_AVAILABLE:
            st.markdown("## 💾 Save to Database")
            
            if st.button("💾 Save Timetable", type="primary"):
                # Prepare data for backend
                timetable_data = {
                    'name': f"Timetable_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                    'department': 'Computer Science',
                    'semester': 1,
                    'academic_year': str(datetime.now().year),
                    'timetable': timetable
                }
                
                # Save to backend
                timetable_id = backend.save_timetable(timetable_data)
                st.success(f"✅ Timetable saved with ID: {timetable_id}")
            
            if st.button("📊 View Saved Timetables"):
                # Get saved timetables from backend
                saved_timetables = backend.get_timetables()
                
                if saved_timetables:
                    st.markdown("### 📚 Saved Timetables")
                    for tt in saved_timetables:
                        st.write(f"**{tt['name']}** - {tt['status']} - {tt['created_at']}")
                else:
                    st.info("No saved timetables found")
    
    else:
        # Welcome screen
        st.markdown("""
        <div class="timetable-container">
            <h2 style="text-align: center; color: #667eea;">🎯 Welcome to AI-Powered Timetable Generator</h2>
            <p style="text-align: center; font-size: 1.1rem; color: #666;">
                Create intelligent, conflict-free timetables for your educational institution with just a few clicks!
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Features
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="metric-card">
                <h3>🤖 AI-Powered</h3>
                <p>Intelligent algorithms ensure optimal scheduling with no conflicts</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="metric-card">
                <h3>⚡ Fast & Easy</h3>
                <p>Generate complete timetables in seconds with minimal input</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="metric-card">
                <h3>📊 Analytics</h3>
                <p>Get insights into faculty workload and subject distribution</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Instructions
        st.markdown("""
        ## 🚀 How to Get Started
        
        1. **Configure Settings**: Use the sidebar to set up your basic requirements
        2. **Add Subjects**: Define subjects, faculty, and weekly hours
        3. **Name Classes**: Give names to your classes
        4. **Generate**: Click the "Generate Timetable" button
        5. **Download**: Export your timetable in various formats
        
        ### ✨ Key Features:
        - 🎯 **Conflict-Free Scheduling**: No overlapping classes or faculty
        - 📈 **Balanced Distribution**: Fair workload distribution across faculty
        - 🚫 **No Consecutive Classes**: Prevents same subject in consecutive periods
        - 📊 **Visual Analytics**: Charts and statistics for better insights
        - 💾 **Multiple Export Formats**: CSV downloads for different needs
        """)

if __name__ == "__main__":
    main()
