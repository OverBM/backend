from fastapi import APIRouter, Depends, HTTPException, status
import pyodbc
from schemas.persona import PersonaCreate, PersonaResponse
from services.persona_service import (
    PersonaDuplicadaError,
    PersonaNoEncontradaError,
    listar,
    obtener,
    crear,
    actualizar,
    eliminar,
)
from database import get_connection

router = APIRouter(prefix='/api/personas', tags=['Personas'])


def get_db():
    with get_connection() as conn:
        yield conn


@router.get('', response_model=list[PersonaResponse])
def listar_personas(conn: pyodbc.Connection = Depends(get_db)):
    return listar(conn)


@router.get('/{doc}', response_model=PersonaResponse)
def obtener_persona(doc: str, conn: pyodbc.Connection = Depends(get_db)):
    try:
        return obtener(conn, doc)
    except PersonaNoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post('', response_model=PersonaResponse, status_code=status.HTTP_201_CREATED)
def crear_persona(data: PersonaCreate, conn: pyodbc.Connection = Depends(get_db)):
    try:
        return crear(conn, data)
    except PersonaDuplicadaError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.put('/{doc}', response_model=PersonaResponse)
def actualizar_persona(doc: str, data: PersonaCreate, conn: pyodbc.Connection = Depends(get_db)):
    try:
        return actualizar(conn, doc, data)
    except PersonaNoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.delete('/{doc}', status_code=status.HTTP_200_OK)
def eliminar_persona(doc: str, conn: pyodbc.Connection = Depends(get_db)):
    try:
        eliminar(conn, doc)
        return {'mensaje': f'Persona con docIdentidad {doc} eliminada'}
    except PersonaNoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
