import json
import os
from datetime import datetime
from typing import List, Dict, Optional
import streamlit as st

class CloudTimetableBackend:
    """Cloud-optimized backend service using Streamlit's session state and external storage"""
    
    def __init__(self):
        self.init_session_state()
    
    def init_session_state(self):
        """Initialize session state for data storage"""
        if 'timetables' not in st.session_state:
            st.session_state.timetables = []
        if 'subjects' not in st.session_state:
            st.session_state.subjects = []
        if 'faculty' not in st.session_state:
            st.session_state.faculty = []
    
    def save_timetable(self, timetable_data: Dict) -> int:
        """Save timetable to session state"""
        timetable_id = len(st.session_state.timetables) + 1
        
        timetable_record = {
            'id': timetable_id,
            'name': timetable_data.get('name', f'Timetable_{datetime.now().strftime("%Y%m%d_%H%M%S")}'),
            'department': timetable_data.get('department', ''),
            'semester': timetable_data.get('semester', 1),
            'academic_year': timetable_data.get('academic_year', str(datetime.now().year)),
            'status': 'generated',
            'created_at': datetime.now().isoformat(),
            'timetable': timetable_data.get('timetable', {})
        }
        
        st.session_state.timetables.append(timetable_record)
        return timetable_id
    
    def get_timetables(self) -> List[Dict]:
        """Get all timetables from session state"""
        return st.session_state.timetables
    
    def get_timetable_slots(self, timetable_id: int) -> List[Dict]:
        """Get timetable slots"""
        for timetable in st.session_state.timetables:
            if timetable['id'] == timetable_id:
                slots = []
                for class_name, class_data in timetable['timetable'].items():
                    for day, periods in class_data.items():
                        for period, slot in enumerate(periods):
                            if isinstance(slot, dict):
                                slots.append({
                                    'class_name': class_name,
                                    'day': day,
                                    'period': period + 1,
                                    'subject': slot.get('subject', ''),
                                    'faculty': slot.get('faculty', '')
                                })
                return slots
        return []
    
    def save_subject(self, name: str, faculty: str, hours_per_week: int, department: str = ""):
        """Save subject to session state"""
        subject_id = len(st.session_state.subjects) + 1
        subject_record = {
            'id': subject_id,
            'name': name,
            'faculty': faculty,
            'hours_per_week': hours_per_week,
            'department': department
        }
        st.session_state.subjects.append(subject_record)
    
    def get_subjects(self) -> List[Dict]:
        """Get all subjects from session state"""
        return st.session_state.subjects
    
    def save_faculty(self, name: str, department: str = "", max_hours: int = 40):
        """Save faculty to session state"""
        faculty_id = len(st.session_state.faculty) + 1
        faculty_record = {
            'id': faculty_id,
            'name': name,
            'department': department,
            'max_hours_per_week': max_hours
        }
        st.session_state.faculty.append(faculty_record)
    
    def get_faculty(self) -> List[Dict]:
        """Get all faculty from session state"""
        return st.session_state.faculty
    
    def export_data(self) -> str:
        """Export all data as JSON string"""
        data = {
            'timetables': st.session_state.timetables,
            'subjects': st.session_state.subjects,
            'faculty': st.session_state.faculty,
            'exported_at': datetime.now().isoformat()
        }
        return json.dumps(data, indent=2)
    
    def import_data(self, json_data: str):
        """Import data from JSON string"""
        try:
            data = json.loads(json_data)
            st.session_state.timetables = data.get('timetables', [])
            st.session_state.subjects = data.get('subjects', [])
            st.session_state.faculty = data.get('faculty', [])
            return True
        except:
            return False

# Global cloud backend instance
cloud_backend = CloudTimetableBackend()
