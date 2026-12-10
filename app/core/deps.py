from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import ErrorNegocio, SinPermiso
from app.core.security import leer_token
from app.models import Rol, Usuario

_bearer = HTTPBearer(auto_error=False)

Db = Annotated[Session, Depends(get_db)]

def usuario_actual(
    db: Db,
    credenciales: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
) -> Usuario:
    if credenciales is None:
        raise ErrorNegocio("Debes iniciar sesión", 401)
    datos = leer_token(credenciales.credentials)
    usuario = db.get(Usuario, int(datos["sub"]))
    if usuario is None or not usuario.activo:
        raise ErrorNegocio("Tu sesión ya no es válida. Inicia sesión de nuevo", 401)
    return usuario

def requiere_rol(*roles: Rol):

    def verificar(usuario: Annotated[Usuario, Depends(usuario_actual)]) -> Usuario:
        if usuario.debe_cambiar_password:
            raise SinPermiso("Debes cambiar tu contraseña antes de continuar")
        if roles and usuario.rol not in roles:
            raise SinPermiso()
        return usuario

    return verificar

UsuarioActual = Annotated[Usuario, Depends(usuario_actual)]
UsuarioHabilitado = Annotated[Usuario, Depends(requiere_rol())]
Admin = Annotated[Usuario, Depends(requiere_rol(Rol.ADMIN))]
Docente = Annotated[Usuario, Depends(requiere_rol(Rol.DOCENTE))]
Estudiante = Annotated[Usuario, Depends(requiere_rol(Rol.ESTUDIANTE))]
AdminODocente = Annotated[Usuario, Depends(requiere_rol(Rol.ADMIN, Rol.DOCENTE))]
