import sqlite3

class Database:
    ruta = 'app/database/database.db'
    def conectar(self):
        conn = sqlite3.connect(self.ruta)
        return conn