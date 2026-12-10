from fastapi import APIRouter, Query

from app.core.deps import Db, Estudiante
from app.schemas.proyeccion import MetaEntrada, ProyeccionRespuesta
from app.services import proyeccion_service

router = APIRouter(prefix="/proyeccion", tags=["7. Proyección"])

@router.get("", response_model=list[ProyeccionRespuesta])
def resumen(db: Db, estudiante: Estudiante):
    return proyeccion_service.resumen(db, estudiante)

@router.get("/{materia_id}", response_model=ProyeccionRespuesta)
def detalle(materia_id: int, db: Db, estudiante: Estudiante, meta: float | None = Query(None, ge=0, le=5)):
    return proyeccion_service.detalle(db, estudiante, materia_id, meta)

@router.put("/{materia_id}/meta", response_model=ProyeccionRespuesta)
def guardar_meta(materia_id: int, datos: MetaEntrada, db: Db, estudiante: Estudiante):
    return proyeccion_service.guardar_meta(db, estudiante, materia_id, datos.meta)
