import re

from pydantic import BaseModel, Field, field_validator

from app.schemas.base import Entrada
from app.schemas.usuario import UsuarioRespuesta

class LoginSolicitud(Entrada):
    cedula: str = Field(min_length=1)
    password: str = Field(min_length=1, max_length=64)

class LoginRespuesta(BaseModel):
    token: str
    usuario: UsuarioRespuesta

class CambioPassword(Entrada):
    actual: str = Field(min_length=1, max_length=64)
    nueva: str = Field(max_length=64)

    @field_validator("nueva")
    @classmethod
    def validar_segura(cls, nueva: str) -> str:
        reglas = [
            (len(nueva) >= 8, "al menos 8 caracteres"),
            (re.search(r"[A-Z]", nueva), "una letra mayúscula"),
            (re.search(r"[a-z]", nueva), "una letra minúscula"),
            (re.search(r"\d", nueva), "un número"),
            (re.search(r"[^A-Za-z0-9\s]", nueva), "un símbolo (por ejemplo ! @ # $ %)"),
            (not re.search(r"\s", nueva), "no tener espacios"),
        ]
        faltan = [texto for cumple, texto in reglas if not cumple]
        if faltan:
            raise ValueError("La contraseña debe tener " + ", ".join(faltan))
        return nueva
