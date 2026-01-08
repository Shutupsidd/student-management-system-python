import mysql.connector
from config import DB_CONFIG

class Database:
    def connect(self):
        return mysql.connector.connect(**DB_CONFIG)

    def create_table(self):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                course VARCHAR(100) NOT NULL
            )
        """)
        conn.commit()
        conn.close()
