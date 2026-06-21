"""SQLite database for storing analysis history."""

import sqlite3
import json
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "resume_analyzer.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            job_role TEXT NOT NULL,
            match_percentage REAL NOT NULL,
            is_eligible INTEGER NOT NULL,
            skills_found TEXT NOT NULL,
            missing_skills TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_analysis(filename, job_role, result):
    conn = get_connection()
    conn.execute(
        """
        INSERT INTO analysis_history
        (filename, job_role, match_percentage, is_eligible, skills_found, missing_skills, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            filename,
            job_role,
            result["match_percentage"],
            1 if result["is_eligible"] else 0,
            json.dumps(result["resume_skills"]),
            json.dumps(result["missing_required"]),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ),
    )
    conn.commit()
    conn.close()


def get_recent_analyses(limit=10):
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM analysis_history ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]
