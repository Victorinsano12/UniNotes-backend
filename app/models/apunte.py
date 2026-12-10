from datetime import datetime

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.materia import Materia

class Apunte(Base):

    __tablename__ = "apuntes"

    id: Mapped[int] = mapped_column(primary_key=True)
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id", ondelete="CASCADE"))
    materia_id: Mapped[int] = mapped_column(ForeignKey("materias.id", ondelete="CASCADE"))
    titulo: Mapped[str] = mapped_column(String(100))
    contenido: Mapped[str] = mapped_column(Text, default="")
    creado_en: Mapped[datetime] = mapped_column(default=datetime.now)
    actualizado_en: Mapped[datetime] = mapped_column(default=datetime.now, onupdate=datetime.now)

    materia: Mapped[Materia] = relationship()
    fotos: Mapped[list["ApunteFoto"]] = relationship(
        cascade="all, delete-orphan", passive_deletes=True, order_by="ApunteFoto.id"
    )

class ApunteFoto(Base):

    __tablename__ = "apunte_fotos"

    id: Mapped[int] = mapped_column(primary_key=True)
    apunte_id: Mapped[int] = mapped_column(ForeignKey("apuntes.id", ondelete="CASCADE"))
    ruta: Mapped[str] = mapped_column(String(255))
    creado_en: Mapped[datetime] = mapped_column(default=datetime.now)
