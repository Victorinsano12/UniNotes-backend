from datetime import date

from pydantic import BaseModel, field_validator

from app.schemas.base import Entrada
from app.schemas.materia import MateriaRespuesta

class NotasCortesEntrada(Entrada):

    estudiante_id: int
    corte1: float | None = None
    corte2: float | None = None
    corte3: float | None = None

    @field_validator("corte1", "corte2", "corte3")
    @classmethod
    def validar_rango(cls, valor: float | None) -> float | None:
        if valor is not None and not 0 <= valor <= 5:
            raise ValueError("La nota debe estar entre 0.0 y 5.0")
        return valor

class GuardarNotasCortes(Entrada):
    notas: list[NotasCortesEntrada]

class FilaCortes(BaseModel):
    estudiante_id: int
    cedula: str
    nombre: str
    corte1: float | None
    corte2: float | None
    corte3: float | None
    definitiva: float
    porcentaje_evaluado: float

class PlanillaCortes(BaseModel):
    materia: MateriaRespuesta
    estudiantes: list[FilaCortes]

class ResumenMateria(BaseModel):
    materia: MateriaRespuesta
    acumulado: float
    porcentaje_evaluado: float
    estado: str

class ResumenCalificaciones(BaseModel):
    promedio: float
    creditos: int
    materias: list[ResumenMateria]

class NotaEvaluacion(BaseModel):
    evaluacion_id: int
    nombre: str
    porcentaje: float
    fecha: date | None
    valor: float | None
    aporte: float | None

class DetalleCalificaciones(BaseModel):
    resumen: ResumenMateria
    evaluaciones: list[NotaEvaluacion]
