"""
Módulo : controlador . operaciones
Define las operaciones CRUD sobre la base de datos .
"""

from modelo.bd import conectar

def agregar(nombre: str, nota: float)-> None: 
    """ Agrega un nuevo estudiante a la base de datos ."""

    con = conectar()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO estudiantes (nombre, nota) VALUES (?, ?)",
          (nombre, nota))
    con.commit()
    con.close()

def listar() -> list:
    """ Devuelve todoa loa regiastros almacenados en la base de datos ."""
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "SELECT id, nombre, nota FROM estudiantes")
    datos = cur.fetchall()
    con.close()
    return datos 

def actualizar (nombre: str, nueva_nota: float) -> None:
    """ Actualiza la nota de un estudiante ."""
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "UPDATE estudiantes SET nota = ? WHERE nombre = ?",
        (nueva_nota, nombre))
    con.commit()
    con.close()

def eliminar(nombre: str) -> None:
    """ Elimina un estudiante de la base de datos por nombre ."""
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "DELETE FROM estudiantes WHERE nombre = ?",
        (nombre,))
    con.commit()
    con.close()