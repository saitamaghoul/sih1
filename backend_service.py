import json
import sqlite3
from datetime import datetime
from typing import List, Dict, Optional
import os

class TimetableBackend:
    """Simple backend service for timetable management"""
    
    def __init__(self, db_path: str = "timetable.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database"""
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
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS timetable_slots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timetable_id INTEGER,
                class_name TEXT,
                day TEXT,
                period INTEGER,
                subject TEXT,
                faculty TEXT,
                FOREIGN KEY (timetable_id) REFERENCES timetables (id)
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
    
    def save_timetable(self, timetable_data: Dict) -> int:
        """Save timetable to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Insert timetable
        cursor.execute('''
            INSERT INTO timetables (name, department, semester, academic_year, status)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            timetable_data.get('name', 'Untitled'),
            timetable_data.get('department', ''),
            timetable_data.get('semester', 1),
            timetable_data.get('academic_year', str(datetime.now().year)),
            'generated'
        ))
        
        timetable_id = cursor.lastrowid
        
        # Insert slots
        for class_name, class_data in timetable_data.get('timetable', {}).items():
            for day, periods in class_data.items():
                for period, slot in enumerate(periods):
                    if isinstance(slot, dict):
                        cursor.execute('''
                            INSERT INTO timetable_slots 
                            (timetable_id, class_name, day, period, subject, faculty)
                            VALUES (?, ?, ?, ?, ?, ?)
                        ''', (
                            timetable_id, class_name, day, period + 1,
                            slot.get('subject', ''), slot.get('faculty', '')
                        ))
        
        conn.commit()
        conn.close()
        return timetable_id
    
    def get_timetables(self) -> List[Dict]:
        """Get all timetables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, department, semester, academic_year, status, created_at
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
                'created_at': row[6]
            })
        
        conn.close()
        return timetables
    
    def get_timetable_slots(self, timetable_id: int) -> List[Dict]:
        """Get timetable slots"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT class_name, day, period, subject, faculty
            FROM timetable_slots
            WHERE timetable_id = ?
            ORDER BY class_name, day, period
        ''', (timetable_id,))
        
        slots = []
        for row in cursor.fetchall():
            slots.append({
                'class_name': row[0],
                'day': row[1],
                'period': row[2],
                'subject': row[3],
                'faculty': row[4]
            })
        
        conn.close()
        return slots
    
    def save_subject(self, name: str, faculty: str, hours_per_week: int, department: str = ""):
        """Save subject to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO subjects (name, faculty, hours_per_week, department)
            VALUES (?, ?, ?, ?)
        ''', (name, faculty, hours_per_week, department))
        
        conn.commit()
        conn.close()
    
    def get_subjects(self) -> List[Dict]:
        """Get all subjects"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, name, faculty, hours_per_week, department FROM subjects')
        
        subjects = []
        for row in cursor.fetchall():
            subjects.append({
                'id': row[0],
                'name': row[1],
                'faculty': row[2],
                'hours_per_week': row[3],
                'department': row[4]
            })
        
        conn.close()
        return subjects
    
    def save_faculty(self, name: str, department: str = "", max_hours: int = 40):
        """Save faculty to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO faculty (name, department, max_hours_per_week)
            VALUES (?, ?, ?)
        ''', (name, department, max_hours))
        
        conn.commit()
        conn.close()
    
    def get_faculty(self) -> List[Dict]:
        """Get all faculty"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, name, department, max_hours_per_week FROM faculty')
        
        faculty = []
        for row in cursor.fetchall():
            faculty.append({
                'id': row[0],
                'name': row[1],
                'department': row[2],
                'max_hours_per_week': row[3]
            })
        
        conn.close()
        return faculty

# Global backend instance
backend = TimetableBackend()