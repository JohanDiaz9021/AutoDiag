import sqlite3

class Database:
    def __init__(self, db_file='data/database.db'):
        self.db_file = db_file
        self.create_tables()

    def get_connection(self):
        """Create a new SQLite connection for each thread."""
        return sqlite3.connect(self.db_file)

    def create_tables(self):
        """Create tables using a separate connection."""
        with self.get_connection() as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS user_profiles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT,
                    profile TEXT
                )
            ''')
            conn.execute('''
                CREATE TABLE IF NOT EXISTS conversation_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT,
                    message TEXT,
                    response TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')

    def store_user_profile(self, user_id, profile):
        """Store user profile in the database."""
        with self.get_connection() as conn:
            conn.execute('INSERT INTO user_profiles (user_id, profile) VALUES (?, ?)', (user_id, profile))

    def get_user_profile(self, user_id):
        """Retrieve user profile from the database."""
        with self.get_connection() as conn:
            cursor = conn.execute('SELECT profile FROM user_profiles WHERE user_id = ?', (user_id,))
            return cursor.fetchone()

    def log_conversation(self, user_id, message, response):
        """Log a conversation entry."""
        with self.get_connection() as conn:
            conn.execute(
                'INSERT INTO conversation_logs (user_id, message, response) VALUES (?, ?, ?)',
                (user_id, message, response)
            )

    def get_conversation_logs(self, user_id):
        """Retrieve all conversation logs for a user."""
        with self.get_connection() as conn:
            cursor = conn.execute(
                'SELECT message, response, timestamp FROM conversation_logs WHERE user_id = ?',
                (user_id,)
            )
            return cursor.fetchall()
