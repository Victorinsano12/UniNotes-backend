from fastapi import APIRouter

from app.core.deps import Db, UsuarioActual
from app.core.security import crear_token
from app.schemas.auth import CambioPassword, LoginRespuesta, LoginSolicitud
from app.schemas.usuario import UsuarioRespuesta
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["1. Autenticación"])

@router.post("/login", response_model=LoginRespuesta)
def login(datos: LoginSolicitud, db: Db):
    usuario = auth_service.iniciar_sesion(db, datos.cedula, datos.password)
    return LoginRespuesta(
        token=crear_token(usuario.id, usuario.rol.value),
        usuario=UsuarioRespuesta.model_validate(usuario),
    )

@router.get("/perfil", response_model=UsuarioRespuesta)
def perfil(usuario: UsuarioActual):
    return usuario

@router.put("/password", response_model=UsuarioRespuesta)
def cambiar_password(datos: CambioPassword, usuario: UsuarioActual, db: Db):
    return auth_service.cambiar_password(db, usuario, datos.actual, datos.nueva)
