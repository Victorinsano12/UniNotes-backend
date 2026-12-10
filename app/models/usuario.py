import enum
from datetime import datetime

from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base

class Rol(str, enum.Enum):
    ADMIN = "ADMIN"
    DOCENTE = "DOCENTE"
    ESTUDIANTE = "ESTUDIANTE"

class Usuario(Base):

    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    cedula: Mapped[str] = mapped_column(String(15), unique=True)
    nombre: Mapped[str] = mapped_column(String(100))
    correo: Mapped[str | None] = mapped_column(String(120))
    password_hash: Mapped[str] = mapped_column(String(100))
    rol: Mapped[Rol] = mapped_column(Enum(Rol))
    programa: Mapped[str | None] = mapped_column(String(100))
    semestre: Mapped[int | None]
    debe_cambiar_password: Mapped[bool] = mapped_column(default=True)
    activo: Mapped[bool] = mapped_column(default=True)
    creado_en: Mapped[datetime] = mapped_column(default=datetime.now)
