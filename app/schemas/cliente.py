import re
from pydantic import BaseModel, field_validator, model_validator
from typing import Optional


def validar_nombre(valor: str) -> str:
    valor = valor.strip()
    if len(valor) < 2:
        raise ValueError("El nombre debe tener al menos 2 caracteres.")
    if len(valor) > 100:
        raise ValueError("El nombre no puede superar los 100 caracteres.")
    if not re.fullmatch(r"[a-zA-ZáéíóúÁÉÍÓÚüÜñÑ\s\'\-]+", valor):
        raise ValueError("El nombre solo puede contener letras, espacios, apóstrofes o guiones.")
    return valor.title()


def validar_telefono(valor: str) -> str:
    valor = valor.strip()
    limpio = re.sub(r"[\s\-\(\)\+]", "", valor)
    if not limpio.isdigit():
        raise ValueError("El telefono solo puede contener digitos y los caracteres: +, -, (, ), espacios.")
    if len(limpio) < 10 or len(limpio) > 13:
        raise ValueError("El telefono debe tener entre 10 y 13 digitos.")
    return valor


class ClienteBase(BaseModel):
    nombre: str
    email: str
    telefono: Optional[str] = None

    @field_validator("nombre")
    @classmethod
    def nombre_valido(cls, v):
        return validar_nombre(v)

    @field_validator("email")
    @classmethod
    def email_valido(cls, v):
        v = v.strip().lower()
        patron = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$"
        if not re.match(patron, v):
            raise ValueError("El formato del correo no es valido. Ejemplo: usuario@dominio.com")
        if len(v) > 150:
            raise ValueError("El correo no puede superar los 150 caracteres.")
        return v

    @field_validator("telefono")
    @classmethod
    def telefono_valido(cls, v):
        if v is None:
            return v
        return validar_telefono(v)


class ClienteCreate(ClienteBase):
    pass


class ClienteUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[str] = None
    telefono: Optional[str] = None

    @field_validator("nombre")
    @classmethod
    def nombre_valido(cls, v):
        if v is None:
            return v
        return validar_nombre(v)

    @field_validator("email")
    @classmethod
    def email_valido(cls, v):
        if v is None:
            return v
        v = v.strip().lower()
        patron = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$"
        if not re.match(patron, v):
            raise ValueError("El formato del correo no es valido.")
        return v

    @field_validator("telefono")
    @classmethod
    def telefono_valido(cls, v):
        if v is None:
            return v
        return validar_telefono(v)

    @model_validator(mode="after")
    def al_menos_un_campo(self):
        if all(v is None for v in [self.nombre, self.email, self.telefono]):
            raise ValueError("Debes enviar al menos un campo para actualizar.")
        return self


class ClienteResponse(ClienteBase):
    id_cliente: int

    class Config:
        from_attributes = True