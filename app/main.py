from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.core.exceptions import registrar_manejadores
from app.routers import (
    actividades, apuntes, auth, calificaciones, horarios, materias, matriculas, proyeccion, usuarios,
)

app = FastAPI(
    title="UniNotes API",
    description="Servicios del backend de UniNotes: notas, horarios y actividades universitarias.",
    version="1.0.0",
)

registrar_manejadores(app)

for modulo in (auth, usuarios, materias, matriculas, horarios, calificaciones, proyeccion, actividades, apuntes):
    app.include_router(modulo.router)

Path(settings.uploads_dir).mkdir(parents=True, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.uploads_dir), name="uploads")

@app.get("/", tags=["Estado"])
def estado():
    return {"app": "UniNotes API", "estado": "ok", "docs": "/docs"}
