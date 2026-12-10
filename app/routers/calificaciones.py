from fastapi import APIRouter

from app.core.deps import AdminODocente, Db, Docente, Estudiante
from app.schemas.calificacion import (
    DetalleCalificaciones, GuardarNotasCortes, PlanillaCortes, ResumenCalificaciones,
)
from app.services import calificaciones_service as servicio

router = APIRouter(tags=["6. Calificaciones"])

@router.get("/materias/{materia_id}/notas", response_model=PlanillaCortes)
def ver_notas(materia_id: int, db: Db, usuario: AdminODocente):
    return servicio.planilla(db, materia_id, usuario)

@router.put("/materias/{materia_id}/notas", response_model=PlanillaCortes)
def guardar_notas(materia_id: int, datos: GuardarNotasCortes, db: Db, docente: Docente):
    return servicio.guardar_notas(db, materia_id, datos.notas, docente)

@router.get("/calificaciones", response_model=ResumenCalificaciones)
def mis_calificaciones(db: Db, estudiante: Estudiante):
    return servicio.resumen_estudiante(db, estudiante)

@router.get("/calificaciones/{materia_id}", response_model=DetalleCalificaciones)
def detalle(materia_id: int, db: Db, estudiante: Estudiante):
    return servicio.detalle_estudiante(db, estudiante, materia_id)
