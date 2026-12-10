from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.exceptions import Conflicto, ErrorNegocio, NoEncontrado
from app.models import Evaluacion, Horario, Matricula, Nota, Usuario
from app.schemas.horario import DIAS
from app.services import usuarios_service
from app.services.comun import obtener_materia, verificar_docente_de_materia

CREDITOS_MAXIMOS = 20

def _matriculas(db: Session, estudiante_id: int) -> list[Matricula]:
    consulta = select(Matricula).where(Matricula.estudiante_id == estudiante_id).order_by(Matricula.fecha)
    return list(db.scalars(consulta))

def consultar_por_cedula(db: Session, cedula: str) -> tuple[Usuario, list[Matricula]]:
    estudiante = usuarios_service.obtener_estudiante_por_cedula(db, cedula)
    return estudiante, _matriculas(db, estudiante.id)

def creditos(matriculas: list[Matricula]) -> int:
    return sum(m.materia.creditos for m in matriculas)

def _se_cruzan(a: Horario, b: Horario) -> bool:
    return a.dia == b.dia and a.hora_inicio < b.hora_fin and b.hora_inicio < a.hora_fin

def matricular(db: Session, cedula: str, materia_id: int) -> Matricula:
    estudiante = usuarios_service.obtener_estudiante_por_cedula(db, cedula)
    if not estudiante.activo:
        raise ErrorNegocio("El estudiante está desactivado")
    materia = obtener_materia(db, materia_id)
    actuales = _matriculas(db, estudiante.id)

    if any(m.materia_id == materia.id for m in actuales):
        raise Conflicto(f"El estudiante ya tiene matriculado {materia.nombre}")

    total = creditos(actuales) + materia.creditos
    if total > CREDITOS_MAXIMOS:
        raise ErrorNegocio(
            f"No se puede matricular: quedaría con {total} créditos y el máximo es {CREDITOS_MAXIMOS}"
        )

    horarios_nueva = list(db.scalars(select(Horario).where(Horario.materia_id == materia.id)))
    ids_actuales = [m.materia_id for m in actuales]
    horarios_actuales = list(db.scalars(select(Horario).where(Horario.materia_id.in_(ids_actuales))))
    for nueva in horarios_nueva:
        for actual in horarios_actuales:
            if _se_cruzan(nueva, actual):
                raise Conflicto(
                    f"Cruce de horario con {actual.materia.nombre} el {DIAS[actual.dia]} "
                    f"de {actual.hora_inicio:%H:%M} a {actual.hora_fin:%H:%M}"
                )

    matricula = Matricula(estudiante_id=estudiante.id, materia_id=materia.id)
    db.add(matricula)
    db.commit()
    db.refresh(matricula)
    return matricula

def retirar(db: Session, matricula_id: int) -> None:
    matricula = db.get(Matricula, matricula_id)
    if matricula is None:
        raise NoEncontrado("La matrícula no existe")
    tiene_notas = db.scalar(
        select(Nota.id)
        .join(Evaluacion, Evaluacion.id == Nota.evaluacion_id)
        .where(Evaluacion.materia_id == matricula.materia_id, Nota.estudiante_id == matricula.estudiante_id)
        .limit(1)
    )
    if tiene_notas:
        raise Conflicto("No se puede retirar el módulo: el estudiante ya tiene notas registradas")
    db.delete(matricula)
    db.commit()

def matriculas_de_materia(db: Session, materia_id: int, usuario: Usuario) -> list[Matricula]:
    materia = obtener_materia(db, materia_id)
    verificar_docente_de_materia(materia, usuario)
    consulta = (
        select(Matricula)
        .join(Usuario, Usuario.id == Matricula.estudiante_id)
        .where(Matricula.materia_id == materia.id)
        .order_by(Usuario.nombre)
    )
    return list(db.scalars(consulta))
