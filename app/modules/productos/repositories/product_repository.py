from app.modules.productos.models.producto import Producto

class ProductRepository:
    def __init__(self, basedatos):
        self.basedatos = basedatos

    def crear(self, productocreando):
        '''
        >>> True: criacion creada correctamente
        '''
        conn = None
        cursor = None
        try:
            conn = self.basedatos.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO productos (nombre, unidad_medida , categoria , subcategoria) VALUES (?,?,?,?)''', 
                (productocreando.nombre, productocreando.unidad_medida, productocreando.categoria, productocreando.subcategoria))
            id_producto = cursor.lastrowid
            productocreando.id_producto = id_producto
            conn.commit()
            return True
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def consultar_por_id(self, id_consultar):
        '''
        >>> Objeto: cuando es encontrado
        >>> None: si no es encontrado
        '''
        conn = None
        cursor = None
        try:
            conn = self.basedatos.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, nombre, unidad_medida, categoria, subcategoria 
                FROM productos WHERE id = ?
            ''', (id_consultar,))
            encontrado = cursor.fetchone()
            if encontrado is not None:
                cambio_a_objeto = Producto(encontrado[1], encontrado[2], encontrado[3], encontrado[4], encontrado[0])
                return cambio_a_objeto
            return None
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def consultar_por_nombre(self, nombre_consultar):
        '''
        >>> lista de objetos: si encontrado
        >>> None: si no encontrados
        '''
        conn = None
        cursor = None
        try:
            conn = self.basedatos.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT  nombre, unidad_medida, categoria, subcategoria, id 
                FROM productos
                WHERE nombre LIKE ? 
            ''', (f'%{nombre_consultar}%',))
            encontrados = cursor.fetchall()
            if encontrados:
                encontrados_a_objetos = [Producto(*item) for item in encontrados]
                return encontrados_a_objetos
            return None
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def actualizar(self, objeto_actualizar):
        '''
        Recibe un objeto con los datos que se van a actualizar
        >>> True: actualizacion hecha correctamente
        >>> False: sin actualizaciones
        '''
        conn = None
        cursor = None
        try:
            conn = self.basedatos.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE productos
                SET nombre = ?, unidad_medida = ?, categoria = ?, subcategoria = ?
                WHERE id = ?
            ''', (objeto_actualizar.nombre, objeto_actualizar.unidad_medida, objeto_actualizar.categoria, objeto_actualizar.subcategoria, objeto_actualizar.id_producto))
            if cursor.rowcount > 0:
                conn.commit()
                return True
            return False
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def eliminar(self, id_eliminar):
        '''
        >>> True: objeto eliminado
        >>> False: no existe id indicado
        '''
        conn = None
        cursor = None
        try:
            conn = self.basedatos.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                DELETE FROM productos
                WHERE id = ?
            ''', (id_eliminar,))
            if cursor.rowcount > 0:
                conn.commit()
                return True
            return False
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()


