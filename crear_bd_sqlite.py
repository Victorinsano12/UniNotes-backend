import re
import sqlite3
from pathlib import Path

CARPETA = Path(__file__).parent
ARCHIVO_BD = CARPETA / "uninotes.db"

def adaptar_a_sqlite(sql: str) -> str:
    sql = re.sub(r"(?m)^(DROP DATABASE|CREATE DATABASE|USE ).*$", "", sql)
    sql = sql.replace("INT AUTO_INCREMENT PRIMARY KEY", "INTEGER PRIMARY KEY AUTOINCREMENT")
    sql = re.sub(r"\)\s*ENGINE\s*=\s*InnoDB", ")", sql)
    sql = re.sub(r"ENUM\([^)]*\)", "TEXT", sql)
    sql = re.sub(r"DATE_ADD\(NOW\(\), INTERVAL (\d+) DAY\)", r"datetime('now', '+\1 days')", sql)
    sql = re.sub(r"DATE_SUB\(NOW\(\), INTERVAL (\d+) DAY\)", r"datetime('now', '-\1 days')", sql)
    return sql

if __name__ == "__main__":
    ARCHIVO_BD.unlink(missing_ok=True)
    conexion = sqlite3.connect(ARCHIVO_BD)
    for archivo in ("01_esquema.sql", "02_datos_prueba.sql"):
        sql = (CARPETA / "database" / archivo).read_text(encoding="utf-8")
        conexion.executescript(adaptar_a_sqlite(sql))
    conexion.commit()
    conexion.close()
    print(f"Base creada: {ARCHIVO_BD}")
