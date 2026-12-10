from datetime import datetime

from pydantic import BaseModel, Field, field_validator

from app.models import Apunte
from app.schemas.base import Entrada

class ApunteEntrada(Entrada):
    materia_id: int
    titulo: str = Field(max_length=100)
    contenido: str = Field(default="", max_length=5000)

    @field_validator("titulo")
    @classmethod
    def titulo_obligatorio(cls, valor: str) -> str:
        if not valor:
            raise ValueError("El título del apunte es obligatorio")
        return valor

class FotoRespuesta(BaseModel):
    id: int
    url: str
    creado_en: datetime

class ApunteRespuesta(BaseModel):
    id: int
    materia_id: int
    materia_nombre: str
    color: str
    titulo: str
    contenido: str
    creado_en: datetime
    actualizado_en: datetime
    fotos: list[FotoRespuesta]

    @classmethod
    def desde(cls, apunte: Apunte) -> "ApunteRespuesta":
        return cls(
            id=apunte.id,
            materia_id=apunte.materia_id,
            materia_nombre=apunte.materia.nombre,
            color=apunte.materia.color,
            titulo=apunte.titulo,
            contenido=apunte.contenido,
            creado_en=apunte.creado_en,
            actualizado_en=apunte.actualizado_en,
            fotos=[
                FotoRespuesta(id=f.id, url=f"uploads/{f.ruta}", creado_en=f.creado_en)
                for f in apunte.fotos
            ],
        )
