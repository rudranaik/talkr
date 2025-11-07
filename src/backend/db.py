"""
Database module for Talkr
Handles SQLite operations for storing transcripts, settings, and plugins
"""
import sqlite3
from datetime import datetime
from typing import Optional, List, Dict, Any
import os


class Database:
    def __init__(self, db_path: str = "talkr.db"):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        """Initialize database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Create transcripts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transcripts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                intent TEXT,
                action_type TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create settings table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)

        # Create plugins table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS plugins (
                name TEXT PRIMARY KEY,
                path TEXT NOT NULL,
                enabled BOOLEAN DEFAULT 1
            )
        """)

        conn.commit()
        conn.close()

    def save_transcript(self, text: str, intent: Optional[str] = None,
                       action_type: Optional[str] = None) -> int:
        """Save a transcript to the database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO transcripts (text, intent, action_type)
            VALUES (?, ?, ?)
        """, (text, intent, action_type))

        transcript_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return transcript_id

    def get_transcripts(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Retrieve recent transcripts"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM transcripts
            ORDER BY created_at DESC
            LIMIT ?
        """, (limit,))

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def set_setting(self, key: str, value: str):
        """Save or update a setting"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT OR REPLACE INTO settings (key, value)
            VALUES (?, ?)
        """, (key, value))

        conn.commit()
        conn.close()

    def get_setting(self, key: str, default: Optional[str] = None) -> Optional[str]:
        """Retrieve a setting value"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT value FROM settings WHERE key = ?
        """, (key,))

        row = cursor.fetchone()
        conn.close()

        return row[0] if row else default

    def insert_transcript(self, text: str, intent: Optional[str] = None,
                         action_type: Optional[str] = None) -> int:
        """Insert a transcript (alias for save_transcript for compatibility)"""
        return self.save_transcript(text, intent, action_type)

    def get_recent_transcripts(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent transcripts (alias for get_transcripts for compatibility)"""
        return self.get_transcripts(limit)

    def close(self):
        """Close database connection"""
        pass  # Using context managers, so no persistent connection


# Alias for compatibility
DatabaseManager = Database
