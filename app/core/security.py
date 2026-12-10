from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.core.config import settings
from app.core.exceptions import ErrorNegocio

_ALGORITMO = "HS256"

def encriptar_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verificar_password(password: str, password_hash: str) -> bool:
    return bcrypt.checkpw(password.encode(), password_hash.encode())

def crear_token(usuario_id: int, rol: str) -> str:
    expira = datetime.now(timezone.utc) + timedelta(minutes=settings.jwt_expira_minutos)
    datos = {"sub": str(usuario_id), "rol": rol, "exp": expira}
    return jwt.encode(datos, settings.jwt_secret, algorithm=_ALGORITMO)

def leer_token(token: str) -> dict:
    try:
        return jwt.decode(token, settings.jwt_secret, algorithms=[_ALGORITMO])
    except jwt.ExpiredSignatureError:
        raise ErrorNegocio("Tu sesión expiró. Inicia sesión de nuevo", 401)
    except jwt.InvalidTokenError:
        raise ErrorNegocio("Sesión no válida. Inicia sesión de nuevo", 401)
