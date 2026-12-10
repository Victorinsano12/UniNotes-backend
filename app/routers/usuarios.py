from fastapi import APIRouter, status

from app.core.deps import Admin, Db
from app.models import Rol
from app.schemas.usuario import EstadoUsuario, UsuarioActualizar, UsuarioCrear, UsuarioRespuesta
from app.services import usuarios_service

router = APIRouter(prefix="/usuarios", tags=["2. Usuarios"])

@router.get("", response_model=list[UsuarioRespuesta])
def listar(db: Db, _: Admin, rol: Rol | None = None, q: str | None = None):
    return usuarios_service.listar(db, rol, q)

@router.get("/{usuario_id}", response_model=UsuarioRespuesta)
def obtener(usuario_id: int, db: Db, _: Admin):
    return usuarios_service.obtener(db, usuario_id)

@router.post("", response_model=UsuarioRespuesta, status_code=status.HTTP_201_CREATED)
def crear(datos: UsuarioCrear, db: Db, _: Admin):
    return usuarios_service.crear(db, datos)

@router.put("/{usuario_id}", response_model=UsuarioRespuesta)
def actualizar(usuario_id: int, datos: UsuarioActualizar, db: Db, admin: Admin):
    return usuarios_service.actualizar(db, usuario_id, datos, admin)

@router.patch("/{usuario_id}/estado", response_model=UsuarioRespuesta)
def cambiar_estado(usuario_id: int, datos: EstadoUsuario, db: Db, admin: Admin):
    return usuarios_service.cambiar_estado(db, usuario_id, datos.activo, admin)

@router.post("/{usuario_id}/restablecer-password", response_model=UsuarioRespuesta)
def restablecer_password(usuario_id: int, db: Db, _: Admin):
    return usuarios_service.restablecer_password(db, usuario_id)

@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(usuario_id: int, db: Db, admin: Admin):
    usuarios_service.eliminar(db, usuario_id, admin)
