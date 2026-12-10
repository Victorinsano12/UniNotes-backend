from datetime import datetime

from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.materia import Materia
from app.models.usuario import Usuario

class Matricula(Base):

    __tablename__ = "matriculas"
    __table_args__ = (UniqueConstraint("estudiante_id", "materia_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id", ondelete="CASCADE"))
    materia_id: Mapped[int] = mapped_column(ForeignKey("materias.id", ondelete="CASCADE"))
    fecha: Mapped[datetime] = mapped_column(default=datetime.now)

    estudiante: Mapped[Usuario] = relationship()
    materia: Mapped[Materia] = relationship()
