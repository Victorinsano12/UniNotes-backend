from fastapi import APIRouter, status

from app.core.deps import Admin, Db, UsuarioHabilitado
from app.schemas.materia import AsignarDocente, MateriaEntrada, MateriaRespuesta
from app.services import materias_service

router = APIRouter(prefix="/materias", tags=["3. Materias"])

@router.get("", response_model=list[MateriaRespuesta])
def listar(db: Db, _: Admin, q: str | None = None):
    return [MateriaRespuesta.desde(m) for m in materias_service.listar(db, q)]

@router.get("/mias", response_model=list[MateriaRespuesta])
def mis_materias(db: Db, usuario: UsuarioHabilitado):
    return [MateriaRespuesta.desde(m) for m in materias_service.mis_materias(db, usuario)]

@router.get("/programas", response_model=list[str])
def programas(db: Db, _: UsuarioHabilitado):
    return materias_service.programas(db)

@router.get("/{materia_id}", response_model=MateriaRespuesta)
def obtener(materia_id: int, db: Db, _: UsuarioHabilitado):
    return MateriaRespuesta.desde(materias_service.obtener(db, materia_id))

@router.post("", response_model=MateriaRespuesta, status_code=status.HTTP_201_CREATED)
def crear(datos: MateriaEntrada, db: Db, _: Admin):
    return MateriaRespuesta.desde(materias_service.crear(db, datos))

@router.put("/{materia_id}", response_model=MateriaRespuesta)
def actualizar(materia_id: int, datos: MateriaEntrada, db: Db, _: Admin):
    return MateriaRespuesta.desde(materias_service.actualizar(db, materia_id, datos))

@router.patch("/{materia_id}/docente", response_model=MateriaRespuesta)
def asignar_docente(materia_id: int, datos: AsignarDocente, db: Db, _: Admin):
    return MateriaRespuesta.desde(materias_service.asignar_docente(db, materia_id, datos.docente_id))

@router.delete("/{materia_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(materia_id: int, db: Db, _: Admin):
    materias_service.eliminar(db, materia_id)
