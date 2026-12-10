from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.exceptions import NoEncontrado, SinPermiso
from app.models import Materia, Matricula, Rol, Usuario

def obtener_materia(db: Session, materia_id: int) -> Materia:
    materia = db.get(Materia, materia_id)
    if materia is None:
        raise NoEncontrado("El módulo no existe")
    return materia

def verificar_docente_de_materia(materia: Materia, usuario: Usuario) -> None:
    if usuario.rol == Rol.ADMIN:
        return
    if materia.docente_id != usuario.id:
        raise SinPermiso("Solo el docente asignado puede gestionar este módulo")

def esta_matriculado(db: Session, estudiante_id: int, materia_id: int) -> bool:
    consulta = select(Matricula.id).where(
        Matricula.estudiante_id == estudiante_id, Matricula.materia_id == materia_id
    )
    return db.scalar(consulta) is not None

def verificar_matriculado(db: Session, estudiante_id: int, materia_id: int) -> None:
    if not esta_matriculado(db, estudiante_id, materia_id):
        raise SinPermiso("No estás matriculado en este módulo")

def estudiantes_matriculados(db: Session, materia_id: int) -> list[Usuario]:
    consulta = (
        select(Usuario)
        .join(Matricula, Matricula.estudiante_id == Usuario.id)
        .where(Matricula.materia_id == materia_id)
        .order_by(Usuario.nombre)
    )
    return list(db.scalars(consulta))

def materias_del_estudiante(db: Session, estudiante_id: int) -> list[Materia]:
    consulta = (
        select(Materia)
        .join(Matricula, Matricula.materia_id == Materia.id)
        .where(Matricula.estudiante_id == estudiante_id)
        .order_by(Materia.nombre)
    )
    return list(db.scalars(consulta))
