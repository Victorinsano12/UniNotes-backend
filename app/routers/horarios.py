from fastapi import APIRouter, status

from app.core.deps import Admin, Db, UsuarioHabilitado
from app.schemas.horario import HorarioEntrada, HorarioRespuesta
from app.services import horarios_service

router = APIRouter(prefix="/horarios", tags=["5. Horario"])

@router.get("", response_model=list[HorarioRespuesta])
def listar(db: Db, _: Admin, materia_id: int | None = None):
    return [HorarioRespuesta.desde(h) for h in horarios_service.listar(db, materia_id)]

@router.get("/mio", response_model=list[HorarioRespuesta])
def mi_horario(db: Db, usuario: UsuarioHabilitado):
    return [HorarioRespuesta.desde(h) for h in horarios_service.mi_horario(db, usuario)]

@router.post("", response_model=HorarioRespuesta, status_code=status.HTTP_201_CREATED)
def crear(datos: HorarioEntrada, db: Db, _: Admin):
    return HorarioRespuesta.desde(horarios_service.crear(db, datos))

@router.put("/{horario_id}", response_model=HorarioRespuesta)
def actualizar(horario_id: int, datos: HorarioEntrada, db: Db, _: Admin):
    return HorarioRespuesta.desde(horarios_service.actualizar(db, horario_id, datos))

@router.delete("/{horario_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(horario_id: int, db: Db, _: Admin):
    horarios_service.eliminar(db, horario_id)
