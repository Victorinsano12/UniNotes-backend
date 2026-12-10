from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.exceptions import ErrorNegocio
from app.core.security import encriptar_password, verificar_password
from app.models import Usuario

def iniciar_sesion(db: Session, cedula: str, password: str) -> Usuario:
    usuario = db.scalar(select(Usuario).where(Usuario.cedula == cedula))
    if usuario is None or not verificar_password(password, usuario.password_hash):
        raise ErrorNegocio("Cédula o contraseña incorrecta", 401)
    if not usuario.activo:
        raise ErrorNegocio("Tu usuario está desactivado. Comunícate con el administrador", 403)
    return usuario

def cambiar_password(db: Session, usuario: Usuario, actual: str, nueva: str) -> Usuario:
    if not verificar_password(actual, usuario.password_hash):
        raise ErrorNegocio("La contraseña actual no es correcta")
    if nueva == usuario.cedula:
        raise ErrorNegocio("La nueva contraseña no puede ser tu cédula")
    if nueva == actual:
        raise ErrorNegocio("La nueva contraseña debe ser diferente a la actual")

    usuario.password_hash = encriptar_password(nueva)
    usuario.debe_cambiar_password = False
    db.commit()
    db.refresh(usuario)
    return usuario
