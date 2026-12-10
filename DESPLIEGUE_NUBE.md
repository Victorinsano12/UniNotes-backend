# Subir el backend a la nube (PythonAnywhere, gratis, sin tarjeta)

Resultado: la API queda en `https://TU_USUARIO.pythonanywhere.com/` y la app funciona desde cualquier red (casa, universidad, datos móviles) sin XAMPP ni el PC encendido.

En la nube la base de datos es **SQLite** (un archivo `uninotes.db`), porque MySQL es de pago en PythonAnywhere. Las tablas y los datos son los mismos: se crean desde los scripts de `database/`. En local se sigue usando MySQL con XAMPP.

## 1. Cuenta
Crea una cuenta **Beginner (gratis)** en https://www.pythonanywhere.com. Tu usuario forma parte de la URL. **No** uses la pestaña Databases.

## 2. Subir el código y crear la base
1. Pestaña **Files** → sube `uninotes_nube.zip` a `/home/TU_USUARIO/`.
2. Pestaña **Consoles** → **Bash** y pega:
```bash
mkdir -p uninotes && cd uninotes && unzip -o ../uninotes_nube.zip
pip3.10 install --user -r requirements.txt
python3.10 crear_bd_sqlite.py
cat > .env <<'EOF'
DATABASE_URL=sqlite:////home/TU_USUARIO/uninotes/uninotes.db
JWT_SECRET=pon-aqui-una-clave-larga-cualquiera
JWT_EXPIRA_MINUTOS=1440
UPLOADS_DIR=uploads
EOF
```
(Cambia `TU_USUARIO` por tu usuario. Son 4 barras después de `sqlite:`.)

## 3. Web app
1. Pestaña **Web** → **Add a new web app** → **Manual configuration** → **Python 3.10**.
2. En **Code**, abre el *WSGI configuration file*, borra todo y pega:
```python
import sys
sys.path.insert(0, "/home/TU_USUARIO/uninotes")
from wsgi import application
```
3. Pulsa **Reload**. Abre `https://TU_USUARIO.pythonanywhere.com/`: debe responder `"estado": "ok"`.

## 4. App Android
En `UniNotes/app/build.gradle.kts`:
```kotlin
val urlBackend = "https://TU_USUARIO.pythonanywhere.com/"
```
Sync y ejecutar.

## Notas
- Para dejar los datos como al inicio, en la consola Bash: `cd ~/uninotes && python3.10 crear_bd_sqlite.py`, y luego **Reload** en la pestaña Web.
- La cuenta gratis pide pulsar **"Run until 3 months from today"** en la pestaña Web cada 3 meses.
