import sqlite3
import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "healthcare_assessments.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            age INTEGER,
            sex TEXT,
            duration_days INTEGER,
            symptoms TEXT,
            severity TEXT,
            history TEXT,
            result TEXT,
            recommendation TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_assessment(data, result, recommendation):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        INSERT INTO assessments
        (timestamp, age, sex, duration_days, symptoms, severity, history, result, recommendation)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["timestamp"],
        data["age"],
        data["sex"],
        data["duration_days"],
        json.dumps(data["symptoms"]),
        data["severity"],
        json.dumps(data["history"]),
        json.dumps(result),
        json.dumps(recommendation),
    ))
    conn.commit()
    conn.close()
