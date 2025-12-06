
import sqlite3
from pathlib import Path

# Absolute path to your database file
DB_PATH = Path(r"C:\Users\LENAVO\Desktop\authentication\DATA\intelligence_platform.db")

def connect_database(db_path=DB_PATH):
    """Connect to SQLite database."""
    return sqlite3.connect(str(db_path))
