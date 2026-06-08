from pydantic import BaseModel, field_validator
import re


class PersonaBase(BaseModel):
    docIdentidad: str
    nombre: str
    edad: int
    correo: str


class PersonaCreate(PersonaBase):
    @field_validator('correo')
    @classmethod
    def validar_correo(cls, v: str) -> str:
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', v):
            raise ValueError('Correo electrónico inválido')
        return v

    @field_validator('edad')
    @classmethod
    def validar_edad(cls, v: int) -> int:
        if v <= 0:
            raise ValueError('La edad debe ser mayor a 0')
        return v

    @field_validator('docIdentidad')
    @classmethod
    def validar_doc(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('El documento de identidad no puede estar vacío')
        return v.strip()

    @field_validator('nombre')
    @classmethod
    def validar_nombre(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('El nombre no puede estar vacío')
        return v.strip()


class PersonaResponse(PersonaBase):
    pass
