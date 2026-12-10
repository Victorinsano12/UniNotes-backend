from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Materia, Meta, Usuario
from app.schemas.materia import MateriaRespuesta
from app.schemas.proyeccion import Escenario, ProyeccionRespuesta
from app.services.calificaciones_service import resumen_materia
from app.services.comun import materias_del_estudiante, obtener_materia, verificar_matriculado

NOTA_MAXIMA = 5.0
METAS_ESCENARIOS = [3.0, 3.5, 4.0, 4.5, 5.0]

def calcular(acumulado: float, evaluado: float, meta: float) -> tuple[float | None, str]:
    faltante = 100 - evaluado
    if faltante <= 0:
        return None, "DEFINITIVA"
    necesaria = round((meta - acumulado) / (faltante / 100), 2)
    if necesaria <= 0:
        return 0.0, "ASEGURADA"
    if necesaria > NOTA_MAXIMA:
        return necesaria, "INALCANZABLE"
    return necesaria, "ALCANZABLE"

def _mensaje(estado: str, acumulado: float, faltante: float, meta: float, necesaria: float | None) -> str:
    if estado == "DEFINITIVA":
        resultado = "alcanzaste" if acumulado >= meta else "no alcanzaste"
        return f"Tu nota final es {acumulado:.2f}: {resultado} la meta de {meta:.1f}."
    if estado == "ASEGURADA":
        return f"Con lo que llevas ya aseguraste la meta de {meta:.1f}."
    if estado == "INALCANZABLE":
        return f"Necesitarías {necesaria:.2f} en el {faltante:g} % que falta: la meta de {meta:.1f} ya no es alcanzable."
    return f"Necesitas {necesaria:.2f} en el {faltante:g} % que falta para llegar a {meta:.1f}."

def _meta_guardada(db: Session, estudiante_id: int, materia_id: int) -> Meta | None:
    return db.scalar(select(Meta).where(Meta.estudiante_id == estudiante_id, Meta.materia_id == materia_id))

def proyectar(
    db: Session, estudiante: Usuario, materia: Materia,
    meta: float | None = None, con_escenarios: bool = False,
) -> ProyeccionRespuesta:
    resumen = resumen_materia(db, materia, estudiante.id)
    guardada = _meta_guardada(db, estudiante.id, materia.id)
    if meta is None:
        meta = guardada.valor if guardada else materia.nota_minima

    acumulado, evaluado = resumen.acumulado, resumen.porcentaje_evaluado
    faltante = round(max(100 - evaluado, 0), 2)
    necesaria, estado = calcular(acumulado, evaluado, meta)

    escenarios = []
    if con_escenarios:
        for m in METAS_ESCENARIOS:
            nota, est = calcular(acumulado, evaluado, m)
            escenarios.append(Escenario(meta=m, nota_necesaria=nota, estado=est))

    return ProyeccionRespuesta(
        materia=MateriaRespuesta.desde(materia),
        acumulado=acumulado,
        porcentaje_evaluado=evaluado,
        porcentaje_faltante=faltante,
        meta=meta,
        meta_guardada=guardada is not None and guardada.valor == meta,
        nota_necesaria=necesaria,
        estado=estado,
        mensaje=_mensaje(estado, acumulado, faltante, meta, necesaria),
        escenarios=escenarios,
    )

def resumen(db: Session, estudiante: Usuario) -> list[ProyeccionRespuesta]:
    return [proyectar(db, estudiante, m) for m in materias_del_estudiante(db, estudiante.id)]

def detalle(db: Session, estudiante: Usuario, materia_id: int, meta: float | None) -> ProyeccionRespuesta:
    materia = obtener_materia(db, materia_id)
    verificar_matriculado(db, estudiante.id, materia.id)
    return proyectar(db, estudiante, materia, meta, con_escenarios=True)

def guardar_meta(db: Session, estudiante: Usuario, materia_id: int, valor: float) -> ProyeccionRespuesta:
    materia = obtener_materia(db, materia_id)
    verificar_matriculado(db, estudiante.id, materia.id)
    meta = _meta_guardada(db, estudiante.id, materia.id)
    if meta is None:
        db.add(Meta(estudiante_id=estudiante.id, materia_id=materia.id, valor=valor))
    else:
        meta.valor = valor
    db.commit()
    return proyectar(db, estudiante, materia, con_escenarios=True)
