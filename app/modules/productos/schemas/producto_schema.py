from pydantic import BaseModel, ConfigDict


class ProductoCreate(BaseModel):
    nombre: str
    unidad_medida: str
    categoria: str
    subcategoria: str

class ProductoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id_producto: int = None
    nombre: str
    unidad_medida: str
    categoria: str
    subcategoria: str


