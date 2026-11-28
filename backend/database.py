
import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).resolve().parent / "helpdesk.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            message TEXT,
            status TEXT,
            category TEXT,
            priority TEXT,
            ticket_id TEXT,
            timestamp TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_conversation(user_id, message, result):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO conversations
        (user_id, message, status, category, priority, ticket_id, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        message,
        result.get("status"),
        result.get("category"),
        result.get("priority"),
        result.get("ticket_id"),
        datetime.now().isoformat()
    ))

    connection.commit()
    connection.close()


initialize_database()

