from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.exceptions import ErrorNegocio, NoEncontrado
from app.models import Actividad, ActividadCompletada, Materia, Matricula, Usuario
from app.schemas.actividad import ActividadEntrada, ActividadRespuesta
from app.services.comun import obtener_materia, verificar_docente_de_materia, verificar_matriculado

ESTADOS = ("PENDIENTE", "COMPLETADA", "VENCIDA")

def estado_para(actividad: Actividad, completada: bool) -> str:
    if completada:
        return "COMPLETADA"
    return "VENCIDA" if actividad.fecha_limite < datetime.now() else "PENDIENTE"

def _verificar_fecha(fecha_limite: datetime) -> None:
    if fecha_limite <= datetime.now():
        raise ErrorNegocio("La fecha límite no puede estar en el pasado")

def _obtener(db: Session, actividad_id: int) -> Actividad:
    actividad = db.get(Actividad, actividad_id)
    if actividad is None:
        raise NoEncontrado("La actividad no existe")
    return actividad

def listar_del_docente(db: Session, docente: Usuario, materia_id: int | None) -> list[ActividadRespuesta]:
    consulta = (
        select(Actividad)
        .join(Materia, Materia.id == Actividad.materia_id)
        .where(Materia.docente_id == docente.id)
        .order_by(Actividad.fecha_limite)
    )
    if materia_id is not None:
        consulta = consulta.where(Actividad.materia_id == materia_id)

    resultado = []
    for actividad in db.scalars(consulta):
        completadas = db.scalar(
            select(func.count()).select_from(ActividadCompletada).where(ActividadCompletada.actividad_id == actividad.id)
        )
        total = db.scalar(
            select(func.count()).select_from(Matricula).where(Matricula.materia_id == actividad.materia_id)
        )
        resultado.append(ActividadRespuesta.desde(actividad, completadas=completadas, total_estudiantes=total))
    return resultado

def crear(db: Session, datos: ActividadEntrada, docente: Usuario) -> Actividad:
    materia = obtener_materia(db, datos.materia_id)
    verificar_docente_de_materia(materia, docente)
    _verificar_fecha(datos.fecha_limite)
    actividad = Actividad(**datos.model_dump())
    db.add(actividad)
    db.commit()
    db.refresh(actividad)
    return actividad

def actualizar(db: Session, actividad_id: int, datos: ActividadEntrada, docente: Usuario) -> Actividad:
    actividad = _obtener(db, actividad_id)
    verificar_docente_de_materia(actividad.materia, docente)
    _verificar_fecha(datos.fecha_limite)
    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.tipo = datos.tipo
    actividad.fecha_limite = datos.fecha_limite
    db.commit()
    db.refresh(actividad)
    return actividad

def eliminar(db: Session, actividad_id: int, docente: Usuario) -> None:
    actividad = _obtener(db, actividad_id)
    verificar_docente_de_materia(actividad.materia, docente)
    db.delete(actividad)
    db.commit()

def listar_del_estudiante(
    db: Session, estudiante: Usuario, estado: str | None, materia_id: int | None
) -> list[ActividadRespuesta]:
    if estado and estado not in ESTADOS:
        raise ErrorNegocio("Estado no válido. Usa PENDIENTE, COMPLETADA o VENCIDA")
    consulta = (
        select(Actividad)
        .join(Matricula, Matricula.materia_id == Actividad.materia_id)
        .where(Matricula.estudiante_id == estudiante.id)
        .order_by(Actividad.fecha_limite)
    )
    if materia_id is not None:
        consulta = consulta.where(Actividad.materia_id == materia_id)

    completadas = set(
        db.scalars(select(ActividadCompletada.actividad_id).where(ActividadCompletada.estudiante_id == estudiante.id))
    )
    resultado = []
    for actividad in db.scalars(consulta):
        estado_actividad = estado_para(actividad, actividad.id in completadas)
        if estado is None or estado == estado_actividad:
            resultado.append(ActividadRespuesta.desde(actividad, estado=estado_actividad))
    return resultado

def _registro(db: Session, actividad_id: int, estudiante_id: int) -> ActividadCompletada | None:
    return db.scalar(
        select(ActividadCompletada).where(
            ActividadCompletada.actividad_id == actividad_id, ActividadCompletada.estudiante_id == estudiante_id
        )
    )

def marcar(db: Session, actividad_id: int, estudiante: Usuario, completada: bool) -> ActividadRespuesta:
    actividad = _obtener(db, actividad_id)
    verificar_matriculado(db, estudiante.id, actividad.materia_id)
    registro = _registro(db, actividad.id, estudiante.id)

    if completada and registro is None:
        if actividad.fecha_limite < datetime.now():
            raise ErrorNegocio("La actividad ya está vencida y no se puede marcar como completada")
        db.add(ActividadCompletada(actividad_id=actividad.id, estudiante_id=estudiante.id))
    elif not completada and registro is not None:
        db.delete(registro)
    db.commit()

    return ActividadRespuesta.desde(actividad, estado=estado_para(actividad, completada))
