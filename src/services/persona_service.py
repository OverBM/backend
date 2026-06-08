from typing import Any
import pyodbc
from repository import persona_repo
from schemas.persona import PersonaCreate, PersonaResponse


class PersonaNoEncontradaError(Exception):
    pass


class PersonaDuplicadaError(Exception):
    pass


def listar(conn: pyodbc.Connection) -> list[PersonaResponse]:
    rows = persona_repo.obtener_todos(conn)
    return [PersonaResponse(**r) for r in rows]


def obtener(conn: pyodbc.Connection, doc: str) -> PersonaResponse:
    row = persona_repo.obtener_por_doc(conn, doc)
    if row is None:
        raise PersonaNoEncontradaError(f'Persona con docIdentidad {doc} no encontrada')
    return PersonaResponse(**row)


def crear(conn: pyodbc.Connection, data: PersonaCreate) -> PersonaResponse:
    existente = persona_repo.obtener_por_doc(conn, data.docIdentidad)
    if existente is not None:
        raise PersonaDuplicadaError(f'Ya existe una persona con docIdentidad {data.docIdentidad}')
    persona_repo.crear(conn, data.model_dump())
    return PersonaResponse(**data.model_dump())


def actualizar(conn: pyodbc.Connection, doc: str, data: PersonaCreate) -> PersonaResponse:
    actualizado = persona_repo.actualizar(conn, doc, data.model_dump())
    if actualizado is None:
        raise PersonaNoEncontradaError(f'Persona con docIdentidad {doc} no encontrada')
    return PersonaResponse(**actualizado)


def eliminar(conn: pyodbc.Connection, doc: str) -> None:
    if not persona_repo.eliminar(conn, doc):
        raise PersonaNoEncontradaError(f'Persona con docIdentidad {doc} no encontrada')
