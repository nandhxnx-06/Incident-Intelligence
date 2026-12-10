
import sqlite3
import json
import os

DB_NAME = "data/issues.db"


def get_connection():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            description TEXT,
            category TEXT,
            severity TEXT,
            root_cause TEXT,
            solutions TEXT,
            developer_response TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_incident(title, description, result):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO incidents (
            title, description, category, severity,
            root_cause, solutions, developer_response
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        title,
        description,
        result.get("category", ""),
        result.get("severity", ""),
        result.get("root_cause", ""),
        json.dumps(result.get("suggested_solutions", [])),
        result.get("developer_response", "")
    ))

    conn.commit()
    conn.close()


def get_all_incidents():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM incidents ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows
