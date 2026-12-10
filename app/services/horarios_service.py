from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.exceptions import Conflicto, ErrorNegocio, NoEncontrado
from app.models import Horario, Materia, Matricula, Rol, Usuario
from app.schemas.horario import DIAS, HorarioEntrada
from app.services.comun import obtener_materia

_ORDEN = (Horario.dia, Horario.hora_inicio)

def listar(db: Session, materia_id: int | None = None) -> list[Horario]:
    consulta = select(Horario).order_by(*_ORDEN)
    if materia_id is not None:
        consulta = consulta.where(Horario.materia_id == materia_id)
    return list(db.scalars(consulta))

def mi_horario(db: Session, usuario: Usuario) -> list[Horario]:
    consulta = select(Horario).join(Materia, Materia.id == Horario.materia_id).order_by(*_ORDEN)
    if usuario.rol == Rol.DOCENTE:
        consulta = consulta.where(Materia.docente_id == usuario.id)
    elif usuario.rol == Rol.ESTUDIANTE:
        consulta = consulta.join(Matricula, Matricula.materia_id == Materia.id).where(
            Matricula.estudiante_id == usuario.id
        )
    return list(db.scalars(consulta))

def _validar(db: Session, datos: HorarioEntrada, excluir_id: int | None = None) -> Materia:
    materia = obtener_materia(db, datos.materia_id)
    if datos.hora_fin <= datos.hora_inicio:
        raise ErrorNegocio("La hora de fin debe ser posterior a la hora de inicio")

    mismo_dia = select(Horario).where(
        Horario.dia == datos.dia,
        Horario.hora_inicio < datos.hora_fin,
        Horario.hora_fin > datos.hora_inicio,
    )
    if excluir_id is not None:
        mismo_dia = mismo_dia.where(Horario.id != excluir_id)

    for clase in db.scalars(mismo_dia):
        rango = f"el {DIAS[clase.dia]} de {clase.hora_inicio:%H:%M} a {clase.hora_fin:%H:%M}"
        if clase.salon.lower() == datos.salon.lower():
            raise Conflicto(f"El salón {clase.salon} ya está ocupado {rango} por {clase.materia.nombre}")
        if materia.docente_id and clase.materia.docente_id == materia.docente_id:
            raise Conflicto(f"El docente ya tiene clase de {clase.materia.nombre} {rango}")
    return materia

def obtener(db: Session, horario_id: int) -> Horario:
    horario = db.get(Horario, horario_id)
    if horario is None:
        raise NoEncontrado("La clase no existe")
    return horario

def crear(db: Session, datos: HorarioEntrada) -> Horario:
    _validar(db, datos)
    horario = Horario(**datos.model_dump())
    db.add(horario)
    db.commit()
    db.refresh(horario)
    return horario

def actualizar(db: Session, horario_id: int, datos: HorarioEntrada) -> Horario:
    horario = obtener(db, horario_id)
    _validar(db, datos, excluir_id=horario.id)
    for campo, valor in datos.model_dump().items():
        setattr(horario, campo, valor)
    db.commit()
    db.refresh(horario)
    return horario

def eliminar(db: Session, horario_id: int) -> None:
    db.delete(obtener(db, horario_id))
    db.commit()
