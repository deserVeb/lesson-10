import sqlite3
from datetime import datetime

class WeatherDatabase:
    def __init__(self, db_name="weather.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS weather (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                datetime TEXT,
                temperature REAL
            )
        """)
        self.conn.commit()

    def insert(self, temperature):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute(
            "INSERT INTO weather (datetime, temperature) VALUES (?, ?)",
            (now, temperature)
        )
        self.conn.commit()
        print(f"[БД] Додано запис: {now} — {temperature}°C")

    def close(self):
        self.conn.close()
