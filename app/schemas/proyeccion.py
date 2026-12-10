from pydantic import BaseModel, Field

from app.schemas.base import Entrada
from app.schemas.materia import MateriaRespuesta

class MetaEntrada(Entrada):
    meta: float = Field(ge=0, le=5)

class Escenario(BaseModel):
    meta: float
    nota_necesaria: float | None
    estado: str

class ProyeccionRespuesta(BaseModel):
    materia: MateriaRespuesta
    acumulado: float
    porcentaje_evaluado: float
    porcentaje_faltante: float
    meta: float
    meta_guardada: bool
    nota_necesaria: float | None
    estado: str
    mensaje: str
    escenarios: list[Escenario] = []
