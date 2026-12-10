from fastapi import APIRouter, status

from app.core.deps import Admin, AdminODocente, Db
from app.schemas.matricula import (
    EstudianteMatriculado, MatriculaEntrada, MatriculaRespuesta, MatriculasEstudiante,
)
from app.schemas.usuario import UsuarioRespuesta
from app.services import matriculas_service

router = APIRouter(prefix="/matriculas", tags=["4. Matrículas"])

def _respuesta(estudiante, matriculas) -> MatriculasEstudiante:
    return MatriculasEstudiante(
        estudiante=UsuarioRespuesta.model_validate(estudiante),
        creditos_matriculados=matriculas_service.creditos(matriculas),
        creditos_maximos=matriculas_service.CREDITOS_MAXIMOS,
        matriculas=[MatriculaRespuesta.desde(m) for m in matriculas],
    )

@router.get("/estudiante/{cedula}", response_model=MatriculasEstudiante)
def consultar_estudiante(cedula: str, db: Db, _: Admin):
    return _respuesta(*matriculas_service.consultar_por_cedula(db, cedula))

@router.post("", response_model=MatriculasEstudiante, status_code=status.HTTP_201_CREATED)
def matricular(datos: MatriculaEntrada, db: Db, _: Admin):
    matriculas_service.matricular(db, datos.cedula, datos.materia_id)
    return _respuesta(*matriculas_service.consultar_por_cedula(db, datos.cedula))

@router.delete("/{matricula_id}", status_code=status.HTTP_204_NO_CONTENT)
def retirar(matricula_id: int, db: Db, _: Admin):
    matriculas_service.retirar(db, matricula_id)

@router.get("/materia/{materia_id}", response_model=list[EstudianteMatriculado])
def estudiantes_de_materia(materia_id: int, db: Db, usuario: AdminODocente):
    return [
        EstudianteMatriculado(matricula_id=m.id, estudiante=UsuarioRespuesta.model_validate(m.estudiante))
        for m in matriculas_service.matriculas_de_materia(db, materia_id, usuario)
    ]
