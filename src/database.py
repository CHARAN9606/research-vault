import sqlite3
from pathlib import Path

# Define database location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "researchvault.db"


# Connect to database
def get_connection():
    return sqlite3.connect(DB_PATH)


# Create database tables
def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    # Papers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS papers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            file_path TEXT,
            topic TEXT,
            status TEXT DEFAULT 'Unread',
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Notes table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            paper_id INTEGER,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (paper_id) REFERENCES papers(id)
        )
    """)

    connection.commit()
    connection.close()