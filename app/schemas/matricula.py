from datetime import datetime

from pydantic import BaseModel, field_validator

from app.models import Matricula
from app.schemas.base import Entrada
from app.schemas.materia import MateriaRespuesta
from app.schemas.usuario import UsuarioRespuesta, validar_cedula

class MatriculaEntrada(Entrada):
    cedula: str
    materia_id: int

    _cedula = field_validator("cedula")(validar_cedula)

class MatriculaRespuesta(BaseModel):
    id: int
    fecha: datetime
    materia: MateriaRespuesta

    @classmethod
    def desde(cls, matricula: Matricula) -> "MatriculaRespuesta":
        return cls(
            id=matricula.id,
            fecha=matricula.fecha,
            materia=MateriaRespuesta.desde(matricula.materia),
        )

class MatriculasEstudiante(BaseModel):
    estudiante: UsuarioRespuesta
    creditos_matriculados: int
    creditos_maximos: int
    matriculas: list[MatriculaRespuesta]

class EstudianteMatriculado(BaseModel):
    matricula_id: int
    estudiante: UsuarioRespuesta
