import pyodbc
from typing import Any


def crear(conn: pyodbc.Connection, params: dict[str, Any]) -> dict[str, Any]:
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Personas (docIdentidad, nombre, edad, correo) VALUES (?, ?, ?, ?)",
        params['docIdentidad'], params['nombre'], params['edad'], params['correo'],
    )
    conn.commit()
    return params


def obtener_todos(conn: pyodbc.Connection) -> list[dict[str, Any]]:
    cursor = conn.cursor()
    cursor.execute("SELECT docIdentidad, nombre, edad, correo FROM Personas")
    rows = cursor.fetchall()
    return [
        {
            'docIdentidad': row[0],
            'nombre': row[1],
            'edad': row[2],
            'correo': row[3],
        }
        for row in rows
    ]


def obtener_por_doc(conn: pyodbc.Connection, doc: str) -> dict[str, Any] | None:
    cursor = conn.cursor()
    cursor.execute(
        "SELECT docIdentidad, nombre, edad, correo FROM Personas WHERE docIdentidad = ?",
        doc,
    )
    row = cursor.fetchone()
    if row is None:
        return None
    return {
        'docIdentidad': row[0],
        'nombre': row[1],
        'edad': row[2],
        'correo': row[3],
    }


def actualizar(conn: pyodbc.Connection, doc: str, params: dict[str, Any]) -> dict[str, Any] | None:
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE Personas SET nombre = ?, edad = ?, correo = ? WHERE docIdentidad = ?",
        params['nombre'], params['edad'], params['correo'], doc,
    )
    conn.commit()
    if cursor.rowcount == 0:
        return None
    return {**params, 'docIdentidad': doc}


def eliminar(conn: pyodbc.Connection, doc: str) -> bool:
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Personas WHERE docIdentidad = ?", doc)
    conn.commit()
    return cursor.rowcount > 0
