from app.models.usuario import Rol, Usuario
from app.models.materia import Materia
from app.models.matricula import Matricula
from app.models.horario import Horario
from app.models.calificacion import Evaluacion, Nota
from app.models.meta import Meta
from app.models.actividad import Actividad, ActividadCompletada, TipoActividad
from app.models.apunte import Apunte, ApunteFoto

__all__ = [
    "Rol", "Usuario", "Materia", "Matricula", "Horario", "Evaluacion", "Nota", "Meta",
    "Actividad", "ActividadCompletada", "TipoActividad", "Apunte", "ApunteFoto",
]
