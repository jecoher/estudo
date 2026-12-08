import sqlite3

class Database:
    ruta = 'database/database.db'
    def conectar(self):
        conn = sqlite3.connect(self.ruta)
        return conn

    def crear_tabla(self):
        conn = None
        cursor = None
        try:
            conn = self.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS productos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT UNIQUE NOT NULL, 
                    unidad_medida TEXT NOT NULL,
                    categoria TEXT NOT NULL,
                    subcategoria TEXT NOT NULL
                )
            ''')
            conn.commit()
            return True
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

# prueba_Database = Database()
# creando_tabla = prueba_Database.crear_tabla()
# if creando_tabla:
#     print('Tabla creada con exito')
# else:
#     print('Error!')
