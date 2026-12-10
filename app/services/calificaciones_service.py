from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.exceptions import ErrorNegocio
from app.models import Evaluacion, Materia, Nota, Usuario
from app.schemas.calificacion import (
    DetalleCalificaciones, FilaCortes, NotaEvaluacion, NotasCortesEntrada, PlanillaCortes,
    ResumenCalificaciones, ResumenMateria,
)
from app.schemas.materia import MateriaRespuesta
from app.services.comun import (
    estudiantes_matriculados, materias_del_estudiante, obtener_materia,
    verificar_docente_de_materia, verificar_matriculado,
)

CORTES = [("Primer corte", 30), ("Segundo corte", 30), ("Tercer corte", 40)]

def evaluaciones_de(db: Session, materia_id: int) -> list[Evaluacion]:
    consulta = select(Evaluacion).where(Evaluacion.materia_id == materia_id).order_by(Evaluacion.id)
    cortes = list(db.scalars(consulta))
    if not cortes:
        cortes = [Evaluacion(materia_id=materia_id, nombre=n, porcentaje=p) for n, p in CORTES]
        db.add_all(cortes)
        db.commit()
    return cortes

def notas_del_estudiante(db: Session, estudiante_id: int, materia_id: int) -> dict[int, float]:
    consulta = (
        select(Nota.evaluacion_id, Nota.valor)
        .join(Evaluacion, Evaluacion.id == Nota.evaluacion_id)
        .where(Evaluacion.materia_id == materia_id, Nota.estudiante_id == estudiante_id)
    )
    return {evaluacion_id: valor for evaluacion_id, valor in db.execute(consulta)}

def calcular_acumulado(evaluaciones: list[Evaluacion], notas: dict[int, float]) -> tuple[float, float]:
    acumulado = sum(notas[e.id] * e.porcentaje / 100 for e in evaluaciones if e.id in notas)
    evaluado = sum(e.porcentaje for e in evaluaciones if e.id in notas)
    return round(acumulado, 2), round(evaluado, 2)

def resumen_materia(db: Session, materia: Materia, estudiante_id: int) -> ResumenMateria:
    acumulado, evaluado = calcular_acumulado(
        evaluaciones_de(db, materia.id), notas_del_estudiante(db, estudiante_id, materia.id)
    )
    if evaluado >= 100:
        estado = "APROBADA" if acumulado >= materia.nota_minima else "REPROBADA"
    else:
        estado = "EN_CURSO"
    return ResumenMateria(
        materia=MateriaRespuesta.desde(materia),
        acumulado=acumulado,
        porcentaje_evaluado=evaluado,
        estado=estado,
    )

def planilla(db: Session, materia_id: int, usuario: Usuario) -> PlanillaCortes:
    materia = obtener_materia(db, materia_id)
    verificar_docente_de_materia(materia, usuario)
    cortes = evaluaciones_de(db, materia.id)
    filas = []
    for estudiante in estudiantes_matriculados(db, materia.id):
        notas = notas_del_estudiante(db, estudiante.id, materia.id)
        definitiva, evaluado = calcular_acumulado(cortes, notas)
        c1, c2, c3 = (notas.get(c.id) for c in cortes)
        filas.append(FilaCortes(
            estudiante_id=estudiante.id, cedula=estudiante.cedula, nombre=estudiante.nombre,
            corte1=c1, corte2=c2, corte3=c3, definitiva=definitiva, porcentaje_evaluado=evaluado,
        ))
    return PlanillaCortes(materia=MateriaRespuesta.desde(materia), estudiantes=filas)

def guardar_notas(db: Session, materia_id: int, entradas: list[NotasCortesEntrada], usuario: Usuario):
    materia = obtener_materia(db, materia_id)
    verificar_docente_de_materia(materia, usuario)
    cortes = evaluaciones_de(db, materia.id)
    matriculados = {e.id for e in estudiantes_matriculados(db, materia.id)}

    for entrada in entradas:
        if entrada.estudiante_id not in matriculados:
            raise ErrorNegocio("Solo se pueden registrar notas a estudiantes matriculados en el módulo")
        valores = (entrada.corte1, entrada.corte2, entrada.corte3)
        for corte, valor in zip(cortes, valores):
            nota = next((n for n in corte.notas if n.estudiante_id == entrada.estudiante_id), None)
            if valor is None:
                if nota is not None:
                    corte.notas.remove(nota)
            elif nota is not None:
                nota.valor = valor
            else:
                corte.notas.append(Nota(estudiante_id=entrada.estudiante_id, valor=valor))
    db.commit()
    return planilla(db, materia_id, usuario)

def resumen_estudiante(db: Session, estudiante: Usuario) -> ResumenCalificaciones:
    materias = [resumen_materia(db, m, estudiante.id) for m in materias_del_estudiante(db, estudiante.id)]
    creditos = sum(r.materia.creditos for r in materias)
    promedio = sum(r.acumulado * r.materia.creditos for r in materias) / creditos if creditos else 0.0
    return ResumenCalificaciones(promedio=round(promedio, 2), creditos=creditos, materias=materias)

def detalle_estudiante(db: Session, estudiante: Usuario, materia_id: int) -> DetalleCalificaciones:
    materia = obtener_materia(db, materia_id)
    verificar_matriculado(db, estudiante.id, materia.id)
    notas = notas_del_estudiante(db, estudiante.id, materia.id)
    evaluaciones = [
        NotaEvaluacion(
            evaluacion_id=e.id,
            nombre=e.nombre,
            porcentaje=e.porcentaje,
            fecha=e.fecha,
            valor=notas.get(e.id),
            aporte=round(notas[e.id] * e.porcentaje / 100, 2) if e.id in notas else None,
        )
        for e in evaluaciones_de(db, materia.id)
    ]
    return DetalleCalificaciones(resumen=resumen_materia(db, materia, estudiante.id), evaluaciones=evaluaciones)
