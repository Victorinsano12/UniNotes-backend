import os
import sys

CARPETA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CARPETA)
os.chdir(CARPETA)

from a2wsgi import ASGIMiddleware

from app.main import app as app_fastapi

application = ASGIMiddleware(app_fastapi)
