from contextlib import contextmanager
import sqlite3
from pathlib import Path
import os

# Database configuration
DB_DIR = Path(os.getenv("DB_DIR", "./db"))
DB_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DB_DIR / "transthermometer.db"

class SqliteService:
    CREATE_NMEA_SENTENCE_TABLE = """
        CREATE TABLE IF NOT EXISTS nmea_sentence (
            id TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            sentence TEXT
        );
    """
    
    def __init__(self, db_path: Path):
        self.db_path = db_path
    
    def init_database(self):
        """Initialize database tables"""
        with self.get_db() as conn:
            cursor = conn.cursor()
            cursor.execute(self.CREATE_NMEA_SENTENCE_TABLE)
            conn.commit()
    
    @contextmanager
    def get_db(self):
        """Context manager for database connections with Row factory"""
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        try:
            yield connection
        finally:
            connection.close()

# Initialize service
sqlite_service = SqliteService(DB_PATH)
sqlite_service.init_database()