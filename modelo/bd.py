import sqlite3
from pathlib import Path

#ruta de almacenamiento de la base de datos
RUTA_BD = Path("datos/estudiantes.db")


def conectar ():
    """ Establece y devuelve la conexión con la base de datos ."""
    RUTA_BD.parent.mkdir(existr_ok=True)
    return sqlite3.connect(RUTA_BD)

def crear_tabla():
    """ Crea la tabla estudiantes si no existe. """
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            nota REAL CHECK (nota >= 0 AND nota <= 5)
        )
    """)
    con.commit()
    con.close()