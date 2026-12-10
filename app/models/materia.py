from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.usuario import Usuario

class Materia(Base):

    __tablename__ = "materias"

    id: Mapped[int] = mapped_column(primary_key=True)
    codigo: Mapped[str] = mapped_column(String(20), unique=True)
    nombre: Mapped[str] = mapped_column(String(100))
    creditos: Mapped[int]
    nota_minima: Mapped[float] = mapped_column(Numeric(3, 2, asdecimal=False), default=3.0)
    color: Mapped[str] = mapped_column(String(7), default="#1E3A8A")
    docente_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id", ondelete="SET NULL"))
    programa: Mapped[str | None] = mapped_column(String(100))
    semestre: Mapped[int | None]

    docente: Mapped[Usuario | None] = relationship()
