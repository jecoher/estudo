from app.modules.productos.repositories.product_repository import ProductRepository
from app.core.database import Database
from app.modules.productos.models.producto import Producto 
from app.modules.productos.services.product_service import ProductService

basedatos = Database()
# creando_basedatos = basedatos.crear_tabla()
repositorio = ProductRepository(basedatos)
servicio = ProductService(basedatos)
producto1 = Producto('CEMENTO votoran', 'SC', 'BRUTOS', 'CEMENTOS', 3 )
# teste_creacion_repositorio = repositorio.crear(producto1)
# if creando_basedatos:
#     print('Base de datos inicializada con exito!')
#     if teste_creacion_repositorio:
#         print(f'producto {producto1.nombre} agregado a la base de datos con exito!')
#         print(producto1)
#     else:
#         print('error')
# else:
#     print('Base datos no fue creada error')
# buscar = repositorio.consultar_por_id(3)
# print(buscar)
# consultar_nombre = repositorio.consultar_por_nombre('cem')
# print(consultar_nombre)
# elimiar_producto = repositorio.eliminar(1)
# if elimiar_producto:
#     print('producto eliminado con exito')
# print(repositorio.consultar_por_id(1))
print(servicio.eliminar_producto(3))
print(servicio.consultar_producto_por_id(3))