from app.core.database import Database
from app.modules.productos.models.producto import Producto

class ProductRepository:
    def __init__(self, basedatos):
        self.basedatos = basedatos

    def crear(self, productocreando):
        conn = None
        cursor = None
        try:
            conn = self.basedatos.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO productos (nombre, unidad_medida , categoria , subcategoria) VALUES (?,?,?,?)''', 
                (productocreando.nombre, productocreando.unidad_medida, productocreando.categoria, productocreando.subcategoria))
            producto_id = cursor.lastrowid
            productocreando.id = producto_id
            conn.commit()
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()
        



        