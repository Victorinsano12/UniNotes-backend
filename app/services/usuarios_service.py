from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.exceptions import Conflicto, ErrorNegocio, NoEncontrado
from app.core.security import encriptar_password
from app.models import Materia, Matricula, Rol, Usuario
from app.schemas.usuario import UsuarioActualizar, UsuarioCrear
from app.services import materias_service

def listar(db: Session, rol: Rol | None = None, busqueda: str | None = None) -> list[Usuario]:
    consulta = select(Usuario).order_by(Usuario.nombre)
    if rol:
        consulta = consulta.where(Usuario.rol == rol)
    if busqueda:
        patron = f"%{busqueda.strip()}%"
        consulta = consulta.where(or_(Usuario.nombre.like(patron), Usuario.cedula.like(patron)))
    return list(db.scalars(consulta))

def obtener(db: Session, usuario_id: int) -> Usuario:
    usuario = db.get(Usuario, usuario_id)
    if usuario is None:
        raise NoEncontrado("El usuario no existe")
    return usuario

def obtener_estudiante_por_cedula(db: Session, cedula: str) -> Usuario:
    usuario = db.scalar(select(Usuario).where(Usuario.cedula == cedula))
    if usuario is None or usuario.rol != Rol.ESTUDIANTE:
        raise NoEncontrado(f"No existe un estudiante con la cédula {cedula}")
    return usuario

def _verificar_cedula_libre(db: Session, cedula: str, excluir_id: int | None = None) -> None:
    existente = db.scalar(select(Usuario).where(Usuario.cedula == cedula))
    if existente is not None and existente.id != excluir_id:
        raise Conflicto(f"Ya existe un usuario con la cédula {cedula}")

def _verificar_programa(db: Session, rol: Rol, programa: str | None) -> None:
    if rol != Rol.ESTUDIANTE:
        return
    if not programa:
        raise ErrorNegocio("El programa académico es obligatorio para los estudiantes")
    if programa not in materias_service.programas(db):
        raise ErrorNegocio(f"El programa '{programa}' no está en la oferta académica")

def crear(db: Session, datos: UsuarioCrear) -> Usuario:
    _verificar_cedula_libre(db, datos.cedula)
    _verificar_programa(db, datos.rol, datos.programa)

    usuario = Usuario(
        cedula=datos.cedula,
        nombre=datos.nombre,
        correo=datos.correo,
        rol=datos.rol,
        programa=datos.programa if datos.rol == Rol.ESTUDIANTE else None,
        semestre=datos.semestre if datos.rol == Rol.ESTUDIANTE else None,
        password_hash=encriptar_password(datos.cedula),
        debe_cambiar_password=True,
    )
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario

def _verificar_cambio_rol(db: Session, usuario: Usuario, nuevo_rol: Rol, admin: Usuario) -> None:
    if nuevo_rol == usuario.rol:
        return
    if usuario.id == admin.id:
        raise ErrorNegocio("No puedes cambiar tu propio rol")
    if usuario.rol == Rol.DOCENTE and db.scalar(
        select(Materia.id).where(Materia.docente_id == usuario.id).limit(1)
    ):
        raise Conflicto("El docente tiene módulos asignados. Reasígnalos antes de cambiarle el rol")
    if usuario.rol == Rol.ESTUDIANTE and db.scalar(
        select(Matricula.id).where(Matricula.estudiante_id == usuario.id).limit(1)
    ):
        raise Conflicto("El estudiante tiene módulos matriculados. Retíralos antes de cambiarle el rol")

def actualizar(db: Session, usuario_id: int, datos: UsuarioActualizar, admin: Usuario) -> Usuario:
    usuario = obtener(db, usuario_id)
    nuevo_rol = datos.rol or usuario.rol
    _verificar_cedula_libre(db, datos.cedula, excluir_id=usuario.id)
    _verificar_cambio_rol(db, usuario, nuevo_rol, admin)
    _verificar_programa(db, nuevo_rol, datos.programa)

    usuario.cedula = datos.cedula
    usuario.nombre = datos.nombre
    usuario.correo = datos.correo
    usuario.rol = nuevo_rol
    usuario.programa = datos.programa if nuevo_rol == Rol.ESTUDIANTE else None
    usuario.semestre = datos.semestre if nuevo_rol == Rol.ESTUDIANTE else None
    db.commit()
    db.refresh(usuario)
    return usuario

def cambiar_estado(db: Session, usuario_id: int, activo: bool, admin: Usuario) -> Usuario:
    usuario = obtener(db, usuario_id)
    if usuario.id == admin.id and not activo:
        raise ErrorNegocio("No puedes desactivar tu propio usuario")
    usuario.activo = activo
    db.commit()
    db.refresh(usuario)
    return usuario

def restablecer_password(db: Session, usuario_id: int) -> Usuario:
    usuario = obtener(db, usuario_id)
    usuario.password_hash = encriptar_password(usuario.cedula)
    usuario.debe_cambiar_password = True
    db.commit()
    db.refresh(usuario)
    return usuario

def eliminar(db: Session, usuario_id: int, admin: Usuario) -> None:
    usuario = obtener(db, usuario_id)
    if usuario.id == admin.id:
        raise ErrorNegocio("No puedes eliminar tu propio usuario")
    if usuario.rol == Rol.DOCENTE and db.scalar(
        select(Materia.id).where(Materia.docente_id == usuario.id).limit(1)
    ):
        raise Conflicto("El docente tiene módulos asignados. Reasígnalos o desactívalo")
    if usuario.rol == Rol.ESTUDIANTE and db.scalar(
        select(Matricula.id).where(Matricula.estudiante_id == usuario.id).limit(1)
    ):
        raise Conflicto("El estudiante tiene módulos matriculados. Desactívalo en lugar de eliminarlo")
    db.delete(usuario)
    db.commit()
