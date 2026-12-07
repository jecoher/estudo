from modules.productos.models.producto import  Producto

lista = [('cemento', 'sc', 'brutos', 'cementos', 0 ), ('cal', 'sc', 'brutos', 'finos', 1 )]
objeto = [Producto(*item) for item in lista]
for p in objeto:
    print(p.nombre)
