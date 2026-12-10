from datetime import time

from pydantic import BaseModel, Field

from app.models import Horario
from app.schemas.base import Entrada

DIAS = {1: "Lunes", 2: "Martes", 3: "Miércoles", 4: "Jueves", 5: "Viernes", 6: "Sábado"}

class HorarioEntrada(Entrada):
    materia_id: int
    dia: int = Field(ge=1, le=6)
    hora_inicio: time
    hora_fin: time
    salon: str = Field(min_length=1, max_length=30)

class HorarioRespuesta(BaseModel):
    id: int
    materia_id: int
    materia_codigo: str
    materia_nombre: str
    color: str
    docente_nombre: str | None
    dia: int
    dia_nombre: str
    hora_inicio: str
    hora_fin: str
    salon: str

    @classmethod
    def desde(cls, horario: Horario) -> "HorarioRespuesta":
        materia = horario.materia
        return cls(
            id=horario.id,
            materia_id=materia.id,
            materia_codigo=materia.codigo,
            materia_nombre=materia.nombre,
            color=materia.color,
            docente_nombre=materia.docente.nombre if materia.docente else None,
            dia=horario.dia,
            dia_nombre=DIAS[horario.dia],
            hora_inicio=horario.hora_inicio.strftime("%H:%M"),
            hora_fin=horario.hora_fin.strftime("%H:%M"),
            salon=horario.salon,
        )
