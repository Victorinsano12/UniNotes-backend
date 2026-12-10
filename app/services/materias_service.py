from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.exceptions import Conflicto, ErrorNegocio
from app.models import Evaluacion, Materia, Nota, Rol, Usuario
from app.schemas.materia import MateriaEntrada
from app.services.comun import materias_del_estudiante, obtener_materia

NOTA_MINIMA_APROBACION = 3.0

def listar(db: Session, busqueda: str | None = None) -> list[Materia]:
    consulta = select(Materia).order_by(Materia.nombre)
    if busqueda:
        patron = f"%{busqueda.strip()}%"
        consulta = consulta.where(or_(Materia.nombre.like(patron), Materia.codigo.like(patron)))
    return list(db.scalars(consulta))

def mis_materias(db: Session, usuario: Usuario) -> list[Materia]:
    if usuario.rol == Rol.DOCENTE:
        consulta = select(Materia).where(Materia.docente_id == usuario.id).order_by(Materia.nombre)
        return list(db.scalars(consulta))
    if usuario.rol == Rol.ESTUDIANTE:
        return materias_del_estudiante(db, usuario.id)
    return listar(db)

def programas(db: Session) -> list[str]:
    consulta = select(Materia.programa).where(Materia.programa.is_not(None)).distinct().order_by(Materia.programa)
    return list(db.scalars(consulta))

def obtener(db: Session, materia_id: int) -> Materia:
    return obtener_materia(db, materia_id)

def _verificar_docente(db: Session, docente_id: int | None) -> None:
    if docente_id is None:
        return
    docente = db.get(Usuario, docente_id)
    if docente is None or docente.rol != Rol.DOCENTE:
        raise ErrorNegocio("El docente seleccionado no existe")
    if not docente.activo:
        raise ErrorNegocio("El docente seleccionado está desactivado")

def _validar(db: Session, datos: MateriaEntrada, excluir_id: int | None = None) -> None:
    existente = db.scalar(select(Materia).where(Materia.codigo == datos.codigo))
    if existente is not None and existente.id != excluir_id:
        raise Conflicto(f"Ya existe un módulo con el código {datos.codigo}")
    _verificar_docente(db, datos.docente_id)

def asignar_docente(db: Session, materia_id: int, docente_id: int | None) -> Materia:
    materia = obtener_materia(db, materia_id)
    _verificar_docente(db, docente_id)
    materia.docente_id = docente_id
    db.commit()
    db.refresh(materia)
    return materia

def crear(db: Session, datos: MateriaEntrada) -> Materia:
    _validar(db, datos)
    materia = Materia(**datos.model_dump(), nota_minima=NOTA_MINIMA_APROBACION)
    db.add(materia)
    db.commit()
    db.refresh(materia)
    return materia

def actualizar(db: Session, materia_id: int, datos: MateriaEntrada) -> Materia:
    materia = obtener_materia(db, materia_id)
    _validar(db, datos, excluir_id=materia.id)
    for campo, valor in datos.model_dump().items():
        setattr(materia, campo, valor)
    materia.nota_minima = NOTA_MINIMA_APROBACION
    db.commit()
    db.refresh(materia)
    return materia

def eliminar(db: Session, materia_id: int) -> None:
    materia = obtener_materia(db, materia_id)
    tiene_notas = db.scalar(
        select(Nota.id)
        .join(Evaluacion, Evaluacion.id == Nota.evaluacion_id)
        .where(Evaluacion.materia_id == materia.id)
        .limit(1)
    )
    if tiene_notas:
        raise Conflicto("No se puede eliminar el módulo porque ya tiene calificaciones registradas")
    db.delete(materia)
    db.commit()
