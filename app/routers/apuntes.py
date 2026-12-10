from fastapi import APIRouter, File, UploadFile, status

from app.core.deps import Db, Estudiante
from app.schemas.apunte import ApunteEntrada, ApunteRespuesta
from app.services import apuntes_service as servicio

router = APIRouter(prefix="/apuntes", tags=["9. Apuntes"])

@router.get("", response_model=list[ApunteRespuesta])
def listar(db: Db, estudiante: Estudiante, materia_id: int | None = None, q: str | None = None):
    return [ApunteRespuesta.desde(a) for a in servicio.listar(db, estudiante, materia_id, q)]

@router.get("/{apunte_id}", response_model=ApunteRespuesta)
def obtener(apunte_id: int, db: Db, estudiante: Estudiante):
    return ApunteRespuesta.desde(servicio.obtener(db, apunte_id, estudiante))

@router.post("", response_model=ApunteRespuesta, status_code=status.HTTP_201_CREATED)
def crear(datos: ApunteEntrada, db: Db, estudiante: Estudiante):
    return ApunteRespuesta.desde(servicio.crear(db, datos, estudiante))

@router.put("/{apunte_id}", response_model=ApunteRespuesta)
def actualizar(apunte_id: int, datos: ApunteEntrada, db: Db, estudiante: Estudiante):
    return ApunteRespuesta.desde(servicio.actualizar(db, apunte_id, datos, estudiante))

@router.delete("/{apunte_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(apunte_id: int, db: Db, estudiante: Estudiante):
    servicio.eliminar(db, apunte_id, estudiante)

@router.post("/{apunte_id}/fotos", response_model=ApunteRespuesta, status_code=status.HTTP_201_CREATED)
async def agregar_foto(apunte_id: int, db: Db, estudiante: Estudiante, foto: UploadFile = File(...)):
    return ApunteRespuesta.desde(await servicio.agregar_foto(db, apunte_id, foto, estudiante))

@router.delete("/fotos/{foto_id}", response_model=ApunteRespuesta)
def eliminar_foto(foto_id: int, db: Db, estudiante: Estudiante):
    return ApunteRespuesta.desde(servicio.eliminar_foto(db, foto_id, estudiante))
