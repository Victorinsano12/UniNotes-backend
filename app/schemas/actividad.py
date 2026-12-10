from datetime import datetime

from pydantic import BaseModel, Field, field_validator

from app.models import Actividad, TipoActividad
from app.schemas.base import Entrada

class ActividadEntrada(Entrada):
    materia_id: int
    titulo: str = Field(min_length=3, max_length=100)
    descripcion: str = Field(default="", max_length=1000)
    tipo: TipoActividad
    fecha_limite: datetime

    @field_validator("fecha_limite")
    @classmethod
    def hora_local(cls, valor: datetime) -> datetime:
        return valor.astimezone().replace(tzinfo=None) if valor.tzinfo else valor

class ActividadRespuesta(BaseModel):
    id: int
    materia_id: int
    materia_nombre: str
    color: str
    titulo: str
    descripcion: str
    tipo: TipoActividad
    fecha_limite: datetime
    creado_en: datetime
    estado: str | None = None
    completadas: int | None = None
    total_estudiantes: int | None = None

    @classmethod
    def desde(cls, actividad: Actividad, **extra) -> "ActividadRespuesta":
        return cls(
            id=actividad.id,
            materia_id=actividad.materia_id,
            materia_nombre=actividad.materia.nombre,
            color=actividad.materia.color,
            titulo=actividad.titulo,
            descripcion=actividad.descripcion,
            tipo=actividad.tipo,
            fecha_limite=actividad.fecha_limite,
            creado_en=actividad.creado_en,
            **extra,
        )
