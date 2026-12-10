from pydantic import Field, field_validator

from app.models import Rol
from app.schemas.base import Entrada, Salida

def validar_cedula(valor: str) -> str:
    if not valor.isdigit() or not 6 <= len(valor) <= 10:
        raise ValueError("La cédula debe tener entre 6 y 10 dígitos, sin puntos ni espacios")
    return valor

class UsuarioActualizar(Entrada):
    cedula: str
    nombre: str = Field(min_length=3, max_length=100)
    correo: str | None = Field(default=None, max_length=120)
    programa: str | None = Field(default=None, max_length=100)
    semestre: int | None = Field(default=None, ge=1, le=12)
    rol: Rol | None = None

    _cedula = field_validator("cedula")(validar_cedula)

    @field_validator("correo")
    @classmethod
    def validar_correo(cls, valor: str | None) -> str | None:
        if not valor:
            return None
        if "@" not in valor or "." not in valor.split("@")[-1]:
            raise ValueError("El correo no tiene un formato válido")
        return valor

class UsuarioCrear(UsuarioActualizar):
    rol: Rol

class EstadoUsuario(Entrada):
    activo: bool

class UsuarioRespuesta(Salida):
    id: int
    cedula: str
    nombre: str
    correo: str | None
    rol: Rol
    programa: str | None
    semestre: int | None
    activo: bool
    debe_cambiar_password: bool
