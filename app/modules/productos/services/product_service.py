from app.modules.productos.models.producto import Producto
from app.modules.productos.repositories.product_repository import ProductRepository



class ProductService:
    def __init__(self, basedatos):
        self.repositorio = ProductRepository(basedatos)

    def crear_producto(self, objetoproducto):
        '''
        >>> True: creacion exitosa
        >>> False: producto ya existe
        '''
        existe = self.repositorio.consultar_por_nombre(objetoproducto.nombre)
        if not existe:
            return self.repositorio.crear(objetoproducto)
  
        else:
            return False

    def consultar_producto_por_id(self, id_consulta):
        '''
        devuelve un objeto si es encontrado
        >>> None: si no encuentra el producto
        '''
        return self.repositorio.consultar_por_id(id_consulta)

    def consultar_producto_por_nombre(self, nombre_consulta):
        '''
        devuelve una lista de objetos si es encontrado
        >>> None: si no encuentra el producto
        '''
        return self.repositorio.consultar_por_nombre(nombre_consulta)

    def actualizar_producto(self, objeto_para_actualizar):
        '''
        >>> True: si encuentra y modifica el producto
        >>> False: no actualizo nada
        >>> None: si no existe el producto en la base de datos
        '''
        if self.consultar_producto_por_id(objeto_para_actualizar.id_producto):
            return self.repositorio.actualizar(objeto_para_actualizar)
        else:
            return None

    def eliminar_producto(self, id_producto_eliminar):
        '''
        >>> True: Producto eliminado con exito
        >>> False: al no encontrar id
        '''
        if self.consultar_producto_por_id(id_producto_eliminar) is not None:
            return self.repositorio.eliminar(id_producto_eliminar)

