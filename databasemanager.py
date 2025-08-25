import sqlite3
from typing import List, Optional, Tuple

class DatabaseManager:
    def __init__(self, db_name: str = ":memory"):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self._initialize_database()

    def _initialize_database(self):
        self.cursor.executescript("""CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY,
            score INTEGER
        )
        """)
        self.connection.commit()

    def add_record(self, score: int):
        self.cursor.execute("INSERT INTO records (score) VALUES (?)", (int(score),))
        self.connection.commit()

    def get_records(self):
        self.cursor.execute("SELECT score FROM records")
        records = self.cursor.fetchall()
        return records
    
    def get_top_3_records(self):
        self.cursor.execute("SELECT score FROM records ORDER BY score DESC LIMIT 3")
        records = self.cursor.fetchall()
        return records
    
    def close(self):
        self.connection.close()