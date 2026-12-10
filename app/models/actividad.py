import enum
from datetime import datetime

from sqlalchemy import Enum, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.materia import Materia

class TipoActividad(str, enum.Enum):
    TAREA = "TAREA"
    ENTREGA = "ENTREGA"
    EXAMEN = "EXAMEN"

class Actividad(Base):

    __tablename__ = "actividades"

    id: Mapped[int] = mapped_column(primary_key=True)
    materia_id: Mapped[int] = mapped_column(ForeignKey("materias.id", ondelete="CASCADE"))
    titulo: Mapped[str] = mapped_column(String(100))
    descripcion: Mapped[str] = mapped_column(Text, default="")
    tipo: Mapped[TipoActividad] = mapped_column(Enum(TipoActividad))
    fecha_limite: Mapped[datetime]
    creado_en: Mapped[datetime] = mapped_column(default=datetime.now)

    materia: Mapped[Materia] = relationship()

class ActividadCompletada(Base):

    __tablename__ = "actividades_completadas"
    __table_args__ = (UniqueConstraint("actividad_id", "estudiante_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    actividad_id: Mapped[int] = mapped_column(ForeignKey("actividades.id", ondelete="CASCADE"))
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id", ondelete="CASCADE"))
    completada_en: Mapped[datetime] = mapped_column(default=datetime.now)
