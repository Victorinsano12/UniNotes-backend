# UniNotes – Backend

Servicios REST de **UniNotes**, hechos con **Python + FastAPI + SQLAlchemy** y conectados a **MySQL**.
La app móvil (repositorio `UniNotes`) consume estos servicios.

**Integrantes:** Victor Amaranto · Esteban Gomez

**Backend en la nube (listo para usar):** https://victortilla.pythonanywhere.com/ · documentación interactiva en https://victortilla.pythonanywhere.com/docs

## Estructura

```
app/
├── main.py              Crea la app FastAPI y registra los routers
├── core/
│   ├── config.py        Lee el archivo .env
│   ├── database.py      Conexión a la base de datos (SQLAlchemy)
│   ├── security.py      Contraseñas cifradas (bcrypt) y tokens JWT
│   ├── deps.py          Usuario actual y control de roles
│   └── exceptions.py    Errores de negocio -> {"detail": "mensaje"}
├── models/              Tablas de la base de datos
├── schemas/             Datos que entran y salen de cada servicio (validación)
├── services/            Reglas de negocio de cada módulo
└── routers/             Endpoints de cada módulo
database/
├── 01_esquema.sql       Crea la base de datos y las tablas
└── 02_datos_prueba.sql  Usuarios, módulos, horarios y notas de ejemplo
crear_bd_sqlite.py       Crea la base en SQLite (solo para el despliegue en la nube)
wsgi.py                  Punto de entrada para PythonAnywhere
```

Cada petición sigue el mismo camino: **router → service → model → base de datos**.
Si se incumple una regla, el service lanza un error de negocio y el backend responde con
`{"detail": "mensaje"}`, que la app muestra al usuario.

## Módulos y endpoints

| Módulo | Rol | Endpoints |
|---|---|---|
| 1. Autenticación | Todos | `POST /auth/login`, `GET /auth/perfil`, `PUT /auth/password` |
| 2. Usuarios | Admin | `GET/POST /usuarios`, `GET/PUT/DELETE /usuarios/{id}`, `PATCH /usuarios/{id}/estado`, `POST /usuarios/{id}/restablecer-password` |
| 3. Módulos académicos | Admin (todos consultan) | `GET/POST /materias`, `GET /materias/mias`, `GET /materias/programas`, `GET/PUT/DELETE /materias/{id}`, `PATCH /materias/{id}/docente` |
| 4. Matrículas | Admin | `GET /matriculas/estudiante/{cedula}`, `POST /matriculas`, `DELETE /matriculas/{id}`, `GET /matriculas/materia/{id}` |
| 5. Horario | Admin (todos consultan) | `GET/POST /horarios`, `GET /horarios/mio`, `PUT/DELETE /horarios/{id}` |
| 6. Calificaciones | Docente carga, estudiante consulta | `GET/PUT /materias/{id}/notas`, `GET /calificaciones`, `GET /calificaciones/{materia_id}` |
| 7. Proyección | Estudiante | `GET /proyeccion`, `GET /proyeccion/{materia_id}?meta=4.0`, `PUT /proyeccion/{materia_id}/meta` |
| 8. Actividades | Docente publica, estudiante completa | `GET /actividades/publicadas`, `POST /actividades`, `PUT/DELETE /actividades/{id}`, `GET /actividades/mias`, `POST/DELETE /actividades/{id}/completar` |
| 9. Apuntes | Estudiante | `GET/POST /apuntes`, `GET/PUT/DELETE /apuntes/{id}`, `POST /apuntes/{id}/fotos`, `DELETE /apuntes/fotos/{id}` |

En la base de datos y en los endpoints los módulos académicos se llaman `materias`; en la app se muestran como **Módulos**.

## Reglas de negocio

| Módulo | Regla | Dónde se valida |
|---|---|---|
| Autenticación | Primer ingreso con la cédula como contraseña y cambio obligatorio. La nueva no puede ser la cédula ni la actual. Un usuario desactivado no puede entrar | `services/auth_service.py`, `schemas/auth.py`, `core/deps.py` |
| Usuarios | Cédula única de 6 a 10 dígitos. El estudiante necesita un programa de la oferta académica. No se cambia el rol de un docente con módulos ni de un estudiante con matrículas. Nadie se cambia su propio rol ni se elimina a sí mismo | `services/usuarios_service.py`, `schemas/usuario.py` |
| Módulos | Código único. La nota para aprobar es siempre 3.0. Solo se asigna un docente activo. No se elimina un módulo con calificaciones | `services/materias_service.py` |
| Matrículas | No se repite un módulo y el máximo es de 20 créditos. No se retira un módulo que ya tiene notas | `services/matriculas_service.py` |
| Horario | La hora de fin va después de la de inicio. No se cruzan clases en el mismo salón ni del mismo docente | `services/horarios_service.py` |
| Calificaciones | Tres cortes de 30 %, 30 % y 40 %. La nota va de 0.0 a 5.0. Solo el docente asignado al módulo registra notas, y solo a estudiantes matriculados | `services/calificaciones_service.py`, `services/comun.py`, `schemas/calificacion.py` |
| Proyección | Si la nota necesaria es mayor que 5.0, la meta es inalcanzable | `services/proyeccion_service.py` |
| Actividades | La fecha límite no puede estar en el pasado. Una actividad vencida no se puede completar | `services/actividades_service.py` |
| Apuntes | Título obligatorio. Máximo 5 fotos JPG o PNG de hasta 5 MB. Cada estudiante solo ve sus apuntes | `services/apuntes_service.py`, `schemas/apunte.py` |

## Instalación local

### 1. Base de datos MySQL (XAMPP)
1. Instala XAMPP y en su panel pulsa **Start** en **MySQL** y en **Apache**.
2. Abre http://localhost/phpmyadmin y entra a la pestaña **Importar**.
3. Importa `database/01_esquema.sql` y después `database/02_datos_prueba.sql`.

`01_esquema.sql` borra y vuelve a crear la base `uninotes`.

### 2. Backend
Necesitas Python 3.11 o superior.

```powershell
cd UniNotes-backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

También puedes hacer doble clic en `iniciar_backend.bat`.
Abre http://localhost:8000/docs para comprobar que funciona.

`DATABASE_URL` en `.env` tiene la forma `mysql+pymysql://USUARIO:CONTRASEÑA@HOST:3306/uninotes`.
En XAMPP es `mysql+pymysql://root:@localhost:3306/uninotes`.

### 3. Conectar la app a este backend local
La app viene apuntando al backend en la nube. Para usar el local, cambia `urlBackend` en
`app/build.gradle.kts` del repositorio de la app:

- Emulador: `http://10.0.2.2:8000/`
- Celular físico en la misma red Wi-Fi: `http://IP_DEL_PC:8000/` (la IP sale con `ipconfig`). Permite el puerto 8000 en el firewall de Windows.

## Despliegue en la nube
El backend está publicado en PythonAnywhere con una base SQLite creada a partir de los mismos scripts.
Los pasos están en `DESPLIEGUE_NUBE.md`.

## Cuentas de prueba

| Rol | Cédula | Contraseña | Nota |
|---|---|---|---|
| Administrador | 1000000001 | admin1234 | |
| Docente | 2000000001 | docente123 | Laura Gómez, con módulos, estudiantes y notas |
| Docente | 2000000002 | 2000000002 | Carlos Pérez, primer ingreso |
| Docente | 2000000003 a 2000000006 | la misma cédula | Docentes sin módulos, para probar Asignar docentes |
| Estudiante | 1100000001 | estudiante123 | Ana Torres, con notas, actividades y apuntes. |
| Estudiante | 1100000002 | 1100000002 | Juan Herrera, primer ingreso |
| Estudiante | 1100000003 | 1100000003 | María López, primer ingreso |

Las cuentas de primer ingreso piden cambiar la contraseña al entrar.
