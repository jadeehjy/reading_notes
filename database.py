import sqlite3

class DatabaseManager:
    def __init__(self, db_name="reading_notes.db"):
        self.db_name = db_name
        self.init_db()

    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row  
        return conn

    def init_db(self):
        conn = self.get_connection()
        with conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL
                )
            ''')
            conn.execute('''
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER,
                    chapter TEXT,
                    key_points TEXT,
                    date_recorded TEXT,
                    FOREIGN KEY(book_id) REFERENCES books(id)
                )
            ''')
        conn.close()