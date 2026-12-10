from datetime import date, datetime

from sqlalchemy import ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.materia import Materia

class Evaluacion(Base):

    __tablename__ = "evaluaciones"

    id: Mapped[int] = mapped_column(primary_key=True)
    materia_id: Mapped[int] = mapped_column(ForeignKey("materias.id", ondelete="CASCADE"))
    nombre: Mapped[str] = mapped_column(String(60))
    porcentaje: Mapped[float] = mapped_column(Numeric(5, 2, asdecimal=False))
    fecha: Mapped[date | None]

    materia: Mapped[Materia] = relationship()
    notas: Mapped[list["Nota"]] = relationship(
        back_populates="evaluacion", cascade="all, delete-orphan", passive_deletes=True
    )

class Nota(Base):

    __tablename__ = "notas"
    __table_args__ = (UniqueConstraint("evaluacion_id", "estudiante_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    evaluacion_id: Mapped[int] = mapped_column(ForeignKey("evaluaciones.id", ondelete="CASCADE"))
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id", ondelete="CASCADE"))
    valor: Mapped[float] = mapped_column(Numeric(3, 2, asdecimal=False))
    actualizado_en: Mapped[datetime] = mapped_column(default=datetime.now, onupdate=datetime.now)

    evaluacion: Mapped[Evaluacion] = relationship(back_populates="notas")
