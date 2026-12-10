from pydantic import BaseModel, ConfigDict

class Entrada(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

class Salida(BaseModel):

    model_config = ConfigDict(from_attributes=True)

class Mensaje(BaseModel):
    detail: str
