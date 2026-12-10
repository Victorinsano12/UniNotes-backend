import re

from pydantic import BaseModel, Field, field_validator

from app.models import Materia
from app.schemas.base import Entrada

class MateriaEntrada(Entrada):
    codigo: str = Field(min_length=3, max_length=20)
    nombre: str = Field(min_length=3, max_length=100)
    creditos: int = Field(ge=1, le=6)
    color: str = "#1E3A8A"
    docente_id: int | None = None
    programa: str | None = Field(default=None, max_length=100)
    semestre: int | None = Field(default=None, ge=1, le=10)

    @field_validator("codigo")
    @classmethod
    def codigo_mayusculas(cls, valor: str) -> str:
        return valor.upper()

    @field_validator("color")
    @classmethod
    def validar_color(cls, valor: str) -> str:
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", valor):
            raise ValueError("El color debe tener el formato #RRGGBB")
        return valor.upper()

class AsignarDocente(Entrada):
    docente_id: int | None = None

class MateriaRespuesta(BaseModel):
    id: int
    codigo: str
    nombre: str
    creditos: int
    nota_minima: float
    color: str
    docente_id: int | None
    docente_nombre: str | None
    programa: str | None
    semestre: int | None

    @classmethod
    def desde(cls, materia: Materia) -> "MateriaRespuesta":
        return cls(
            id=materia.id,
            codigo=materia.codigo,
            nombre=materia.nombre,
            creditos=materia.creditos,
            nota_minima=materia.nota_minima,
            color=materia.color,
            docente_id=materia.docente_id,
            docente_nombre=materia.docente.nombre if materia.docente else None,
            programa=materia.programa,
            semestre=materia.semestre,
        )
