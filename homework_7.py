import sqlite3

class Database:
    def __init__(self, frog="games.db"):
        self.conn = sqlite3.connect(frog)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self.init_db()
    
    def init_db(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS games(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT NOT NULL,
                            rating INTEGER,
                            author TEXT,
                            genre TEXT
                            )""")
        self.conn.commit()

    def add(self, name: str, rating: int, author: str, genre: str):
        self.cursor.execute("INSERT INTO games (name, rating, author, genre) VALUES (?,?,?,?)",
                            (name, rating, author, genre))
        self.conn.commit()

    def get_all(self) -> list:
        self.cursor.execute("SELECT * FROM games")
        return self.cursor.fetchall()
    
    def search(self, query:str) -> list:
        self.cursor.execute("SELECT * FROM games WHERE name LIKE = ? OR WHERE author LIKE = ?",
                            (f"%{query}%", f"%{query}%"))
        return self.cursor.fetchall()
    
    def update(self, game_id: int, title: str, rating: int, author: str, genre: str):
        self.cursor.execute("UPDATE games SET name = ?, SET rating=?, author=?, genre=? WHERE id = ?",
                            (title, rating, author, genre, game_id))
        self.conn.commit()

    def delete(self):
        self.cursor.execute("DELETE FROM games")
        self.conn.commit()

    def close(self):
        self.conn.close()
