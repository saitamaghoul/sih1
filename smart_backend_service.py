import json
import os
from datetime import datetime
from typing import List, Dict, Optional
import streamlit as st

class SmartTimetableBackend:
    """
    Smart backend that works with both Streamlit free and external databases
    Automatically detects available storage options and uses the best one
    """
    
    def __init__(self):
        self.storage_type = self._detect_storage_type()
        self.init_storage()
    
    def _detect_storage_type(self) -> str:
        """Detect what storage options are available"""
        # Check for environment variables that indicate external DB
        if os.getenv('DATABASE_URL') or os.getenv('SUPABASE_URL'):
            return 'external_db'
        elif os.getenv('STREAMLIT_CLOUD'):
            return 'session_state'
        else:
            return 'local_sqlite'
    
    def init_storage(self):
        """Initialize storage based on detected type"""
        if self.storage_type == 'session_state':
            self._init_session_state()
        elif self.storage_type == 'local_sqlite':
            self._init_sqlite()
        else:
            self._init_external_db()
    
    def _init_session_state(self):
        """Initialize session state storage"""
        if 'timetables' not in st.session_state:
            st.session_state.timetables = []
        if 'subjects' not in st.session_state:
            st.session_state.subjects = []
        if 'faculty' not in st.session_state:
            st.session_state.faculty = []
    
    def _init_sqlite(self):
        """Initialize local SQLite storage"""
        import sqlite3
        self.db_path = "timetable.db"
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create tables
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS timetables (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                department TEXT,
                semester INTEGER,
                academic_year TEXT,
                status TEXT DEFAULT 'draft',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                data TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                faculty TEXT,
                hours_per_week INTEGER,
                department TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS faculty (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                department TEXT,
                max_hours_per_week INTEGER DEFAULT 40
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def _init_external_db(self):
        """Initialize external database connection"""
        # This would be implemented based on your chosen external DB
        # For now, fall back to session state
        self.storage_type = 'session_state'
        self._init_session_state()
    
    def save_timetable(self, timetable_data: Dict) -> int:
        """Save timetable using the best available storage"""
        if self.storage_type == 'session_state':
            return self._save_to_session_state(timetable_data)
        elif self.storage_type == 'local_sqlite':
            return self._save_to_sqlite(timetable_data)
        else:
            return self._save_to_external_db(timetable_data)
    
    def _save_to_session_state(self, timetable_data: Dict) -> int:
        """Save to session state"""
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
    
    def _save_to_sqlite(self, timetable_data: Dict) -> int:
        """Save to local SQLite database"""
        import sqlite3
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO timetables (name, department, semester, academic_year, status, data)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            timetable_data.get('name', f'Timetable_{datetime.now().strftime("%Y%m%d_%H%M%S")}'),
            timetable_data.get('department', ''),
            timetable_data.get('semester', 1),
            timetable_data.get('academic_year', str(datetime.now().year)),
            'generated',
            json.dumps(timetable_data.get('timetable', {}))
        ))
        
        timetable_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return timetable_id
    
    def _save_to_external_db(self, timetable_data: Dict) -> int:
        """Save to external database"""
        # Implement based on your external DB choice
        # For now, fall back to session state
        return self._save_to_session_state(timetable_data)
    
    def get_timetables(self) -> List[Dict]:
        """Get all timetables"""
        if self.storage_type == 'session_state':
            return st.session_state.timetables
        elif self.storage_type == 'local_sqlite':
            return self._get_from_sqlite()
        else:
            return self._get_from_external_db()
    
    def _get_from_sqlite(self) -> List[Dict]:
        """Get timetables from SQLite"""
        import sqlite3
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, department, semester, academic_year, status, created_at, data
            FROM timetables ORDER BY created_at DESC
        ''')
        
        timetables = []
        for row in cursor.fetchall():
            timetables.append({
                'id': row[0],
                'name': row[1],
                'department': row[2],
                'semester': row[3],
                'academic_year': row[4],
                'status': row[5],
                'created_at': row[6],
                'timetable': json.loads(row[7]) if row[7] else {}
            })
        
        conn.close()
        return timetables
    
    def _get_from_external_db(self) -> List[Dict]:
        """Get timetables from external database"""
        # Implement based on your external DB choice
        return []
    
    def get_storage_info(self) -> Dict:
        """Get information about current storage type"""
        info = {
            'type': self.storage_type,
            'persistent': self.storage_type != 'session_state',
            'description': self._get_storage_description()
        }
        return info
    
    def _get_storage_description(self) -> str:
        """Get human-readable description of storage type"""
        descriptions = {
            'session_state': 'Session-based storage (data lost on app restart)',
            'local_sqlite': 'Local SQLite database (persistent on local machine)',
            'external_db': 'External database (fully persistent and scalable)'
        }
        return descriptions.get(self.storage_type, 'Unknown storage type')
    
    def export_data(self) -> str:
        """Export all data as JSON"""
        data = {
            'timetables': self.get_timetables(),
            'storage_info': self.get_storage_info(),
            'exported_at': datetime.now().isoformat()
        }
        return json.dumps(data, indent=2)
    
    def import_data(self, json_data: str) -> bool:
        """Import data from JSON"""
        try:
            data = json.loads(json_data)
            if self.storage_type == 'session_state':
                st.session_state.timetables = data.get('timetables', [])
            # Add other storage type imports as needed
            return True
        except:
            return False

# Global smart backend instance
smart_backend = SmartTimetableBackend()
