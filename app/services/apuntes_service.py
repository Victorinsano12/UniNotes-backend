import uuid
from pathlib import Path

from fastapi import UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import ErrorNegocio, NoEncontrado, SinPermiso
from app.models import Apunte, ApunteFoto, Usuario
from app.schemas.apunte import ApunteEntrada
from app.services.comun import verificar_matriculado

MAX_FOTOS = 5
MAX_BYTES = 5 * 1024 * 1024
EXTENSIONES = {"image/jpeg": ".jpg", "image/png": ".png"}

def _carpeta() -> Path:
    carpeta = Path(settings.uploads_dir) / "apuntes"
    carpeta.mkdir(parents=True, exist_ok=True)
    return carpeta

def listar(db: Session, estudiante: Usuario, materia_id: int | None, busqueda: str | None) -> list[Apunte]:
    consulta = select(Apunte).where(Apunte.estudiante_id == estudiante.id).order_by(Apunte.actualizado_en.desc())
    if materia_id is not None:
        consulta = consulta.where(Apunte.materia_id == materia_id)
    if busqueda:
        consulta = consulta.where(Apunte.titulo.like(f"%{busqueda.strip()}%"))
    return list(db.scalars(consulta))

def obtener(db: Session, apunte_id: int, estudiante: Usuario) -> Apunte:
    apunte = db.get(Apunte, apunte_id)
    if apunte is None:
        raise NoEncontrado("El apunte no existe")
    if apunte.estudiante_id != estudiante.id:
        raise SinPermiso("Este apunte no es tuyo")
    return apunte

def crear(db: Session, datos: ApunteEntrada, estudiante: Usuario) -> Apunte:
    verificar_matriculado(db, estudiante.id, datos.materia_id)
    apunte = Apunte(estudiante_id=estudiante.id, **datos.model_dump())
    db.add(apunte)
    db.commit()
    db.refresh(apunte)
    return apunte

def actualizar(db: Session, apunte_id: int, datos: ApunteEntrada, estudiante: Usuario) -> Apunte:
    apunte = obtener(db, apunte_id, estudiante)
    verificar_matriculado(db, estudiante.id, datos.materia_id)
    apunte.materia_id = datos.materia_id
    apunte.titulo = datos.titulo
    apunte.contenido = datos.contenido
    db.commit()
    db.refresh(apunte)
    return apunte

def _borrar_archivo(ruta: str) -> None:
    (Path(settings.uploads_dir) / ruta).unlink(missing_ok=True)

def eliminar(db: Session, apunte_id: int, estudiante: Usuario) -> None:
    apunte = obtener(db, apunte_id, estudiante)
    rutas = [f.ruta for f in apunte.fotos]
    db.delete(apunte)
    db.commit()
    for ruta in rutas:
        _borrar_archivo(ruta)

async def agregar_foto(db: Session, apunte_id: int, archivo: UploadFile, estudiante: Usuario) -> Apunte:
    apunte = obtener(db, apunte_id, estudiante)
    if len(apunte.fotos) >= MAX_FOTOS:
        raise ErrorNegocio(f"Un apunte puede tener máximo {MAX_FOTOS} fotos")
    extension = EXTENSIONES.get(archivo.content_type or "")
    if extension is None:
        raise ErrorNegocio("Solo se permiten imágenes JPG o PNG")
    contenido = await archivo.read()
    if len(contenido) > MAX_BYTES:
        raise ErrorNegocio("La foto supera el tamaño máximo de 5 MB")

    nombre = f"{uuid.uuid4().hex}{extension}"
    (_carpeta() / nombre).write_bytes(contenido)
    apunte.fotos.append(ApunteFoto(ruta=f"apuntes/{nombre}"))
    db.commit()
    db.refresh(apunte)
    return apunte

def eliminar_foto(db: Session, foto_id: int, estudiante: Usuario) -> Apunte:
    foto = db.get(ApunteFoto, foto_id)
    if foto is None:
        raise NoEncontrado("La foto no existe")
    apunte = obtener(db, foto.apunte_id, estudiante)
    ruta = foto.ruta
    apunte.fotos.remove(foto)
    db.commit()
    _borrar_archivo(ruta)
    db.refresh(apunte)
    return apunte
