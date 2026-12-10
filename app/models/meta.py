from sqlalchemy import ForeignKey, Numeric, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base

class Meta(Base):

    __tablename__ = "metas"
    __table_args__ = (UniqueConstraint("estudiante_id", "materia_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id", ondelete="CASCADE"))
    materia_id: Mapped[int] = mapped_column(ForeignKey("materias.id", ondelete="CASCADE"))
    valor: Mapped[float] = mapped_column(Numeric(3, 2, asdecimal=False))
