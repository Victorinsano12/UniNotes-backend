from fastapi import APIRouter, status

from app.core.deps import Db, Docente, Estudiante
from app.schemas.actividad import ActividadEntrada, ActividadRespuesta
from app.services import actividades_service as servicio

router = APIRouter(prefix="/actividades", tags=["8. Actividades"])

@router.get("/publicadas", response_model=list[ActividadRespuesta])
def publicadas(db: Db, docente: Docente, materia_id: int | None = None):
    return servicio.listar_del_docente(db, docente, materia_id)

@router.post("", response_model=ActividadRespuesta, status_code=status.HTTP_201_CREATED)
def crear(datos: ActividadEntrada, db: Db, docente: Docente):
    return ActividadRespuesta.desde(servicio.crear(db, datos, docente))

@router.put("/{actividad_id}", response_model=ActividadRespuesta)
def actualizar(actividad_id: int, datos: ActividadEntrada, db: Db, docente: Docente):
    return ActividadRespuesta.desde(servicio.actualizar(db, actividad_id, datos, docente))

@router.delete("/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(actividad_id: int, db: Db, docente: Docente):
    servicio.eliminar(db, actividad_id, docente)

@router.get("/mias", response_model=list[ActividadRespuesta])
def mis_actividades(db: Db, estudiante: Estudiante, estado: str | None = None, materia_id: int | None = None):
    return servicio.listar_del_estudiante(db, estudiante, estado, materia_id)

@router.post("/{actividad_id}/completar", response_model=ActividadRespuesta)
def completar(actividad_id: int, db: Db, estudiante: Estudiante):
    return servicio.marcar(db, actividad_id, estudiante, completada=True)

@router.delete("/{actividad_id}/completar", response_model=ActividadRespuesta)
def desmarcar(actividad_id: int, db: Db, estudiante: Estudiante):
    return servicio.marcar(db, actividad_id, estudiante, completada=False)
