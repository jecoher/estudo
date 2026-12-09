
from app.core.database import Database
from app.modules.productos.models.producto import Producto 
from app.modules.productos.services.product_service import ProductService
from app.modules.productos.schemas.producto_schema import ProductoCreate, ProductoResponse


basedatos = Database()
servicio = ProductService(basedatos)
productoapi = ProductoCreate(nombre='caja sobreponer 26 modulos',unidad_medida='un',categoria='electricos',subcategoria='cajas')
entidadproducto = Producto(nombre=productoapi.nombre, unidad_medida=productoapi.unidad_medida, categoria=productoapi.categoria, subcategoria=productoapi.subcategoria)
crear_producto = servicio.crear_producto(entidadproducto)
if crear_producto:
    respuestaapi = ProductoResponse.model_validate(entidadproducto)
    print(respuestaapi.model_dump()) #{'id_producto': 9, 'nombre': 'CAJA SOBREPONER 26 MODULOS', 'unidad_medida': 'UN', 'categoria': 'ELECTRICOS', 'subcategoria': 'CAJAS'}
    print(entidadproducto.id_producto) 
else:
    print('False')




