from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

class ErrorNegocio(Exception):

    def __init__(self, mensaje: str, status_code: int = 400):
        super().__init__(mensaje)
        self.mensaje = mensaje
        self.status_code = status_code

class NoEncontrado(ErrorNegocio):
    def __init__(self, mensaje: str):
        super().__init__(mensaje, 404)

class SinPermiso(ErrorNegocio):
    def __init__(self, mensaje: str = "No tienes permiso para realizar esta acción"):
        super().__init__(mensaje, 403)

class Conflicto(ErrorNegocio):
    def __init__(self, mensaje: str):
        super().__init__(mensaje, 409)

_MENSAJES = {
    "missing": "es obligatorio",
    "string_too_short": "debe tener al menos {min_length} caracteres",
    "string_too_long": "debe tener máximo {max_length} caracteres",
    "greater_than_equal": "debe ser mayor o igual a {ge}",
    "greater_than": "debe ser mayor que {gt}",
    "less_than_equal": "debe ser menor o igual a {le}",
    "less_than": "debe ser menor que {lt}",
    "int_parsing": "debe ser un número entero",
    "float_parsing": "debe ser un número",
    "time_parsing": "debe tener el formato HH:MM",
    "date_parsing": "debe ser una fecha válida (AAAA-MM-DD)",
    "datetime_parsing": "debe ser una fecha y hora válida",
    "datetime_from_date_parsing": "debe ser una fecha y hora válida",
    "enum": "no es un valor permitido",
}

def _traducir(error: dict) -> str:
    if error["type"] == "value_error":
        return str(error["msg"]).removeprefix("Value error, ")
    campo = error["loc"][-1] if error.get("loc") else "dato"
    plantilla = _MENSAJES.get(error["type"])
    texto = plantilla.format(**error.get("ctx", {})) if plantilla else error["msg"]
    return f"El campo '{campo}' {texto}"

def registrar_manejadores(app: FastAPI) -> None:
    @app.exception_handler(ErrorNegocio)
    async def manejar_error_negocio(_: Request, exc: ErrorNegocio):
        return JSONResponse(status_code=exc.status_code, content={"detail": exc.mensaje})

    @app.exception_handler(RequestValidationError)
    async def manejar_validacion(_: Request, exc: RequestValidationError):
        return JSONResponse(status_code=422, content={"detail": _traducir(exc.errors()[0])})
