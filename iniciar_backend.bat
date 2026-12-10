@echo off
REM Inicia el backend de UniNotes. Antes, enciende MySQL en el panel de XAMPP.
cd /d "%~dp0"
if not exist .venv (
    python -m venv .venv
    .venv\Scripts\pip install -r requirements.txt
)
if not exist .env copy .env.example .env
echo Backend en http://localhost:8000/docs  (Ctrl+C para detenerlo)
.venv\Scripts\python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause
