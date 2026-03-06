import re
from pydantic import BaseModel, field_validator, model_validator
from typing import Optional
from enum import Enum


class EstadoOrden(str, Enum):
    PENDIENTE  = "pendiente"
    EN_PROCESO = "en_proceso"
    COMPLETADA = "completada"
    CANCELADA  = "cancelada"


class PrioridadOrden(str, Enum):
    BAJA    = "baja"
    MEDIA   = "media"
    ALTA    = "alta"
    URGENTE = "urgente"


class OrdenBase(BaseModel):
    id_vehiculo: int
    falla: str
    descripcion_detallada: Optional[str] = None
    estado: EstadoOrden = EstadoOrden.PENDIENTE
    prioridad: PrioridadOrden = PrioridadOrden.MEDIA
    costo_estimado: Optional[float] = None

    @field_validator("id_vehiculo")
    @classmethod
    def vehiculo_id_positivo(cls, v):
        if v <= 0:
            raise ValueError("El ID del vehículo debe ser un número positivo.")
        return v

    @field_validator("falla")
    @classmethod
    def falla_valida(cls, v):
        v = v.strip()
        if len(v) < 5:
            raise ValueError("La falla debe tener al menos 5 caracteres.")
        if len(v) > 200:
            raise ValueError("La falla no puede superar los 200 caracteres.")
        if re.search(r"[<>{};]", v):
            raise ValueError("La falla contiene caracteres no permitidos.")
        return v.capitalize()

    @field_validator("descripcion_detallada")
    @classmethod
    def descripcion_valida(cls, v):
        if v is None:
            return v
        v = v.strip()
        if len(v) < 10:
            raise ValueError("La descripción detallada debe tener al menos 10 caracteres.")
        if len(v) > 1000:
            raise ValueError("La descripción no puede superar los 1000 caracteres.")
        if re.search(r"[<>{};]", v):
            raise ValueError("La descripción contiene caracteres no permitidos.")
        return v

    @field_validator("costo_estimado")
    @classmethod
    def costo_valido(cls, v):
        if v is None:
            return v
        if v < 0:
            raise ValueError("El costo estimado no puede ser negativo.")
        if v > 9_999_999.99:
            raise ValueError("El costo estimado parece demasiado alto.")
        return round(v, 2)


class OrdenCreate(OrdenBase):
    pass


class OrdenUpdate(BaseModel):
    id_vehiculo: Optional[int] = None
    falla: Optional[str] = None
    descripcion_detallada: Optional[str] = None
    estado: Optional[EstadoOrden] = None
    prioridad: Optional[PrioridadOrden] = None
    costo_estimado: Optional[float] = None

    @field_validator("id_vehiculo")
    @classmethod
    def vehiculo_id_positivo(cls, v):
        if v is None:
            return v
        if v <= 0:
            raise ValueError("El ID del vehículo debe ser un número positivo.")
        return v

    @field_validator("falla")
    @classmethod
    def falla_valida(cls, v):
        if v is None:
            return v
        v = v.strip()
        if len(v) < 5:
            raise ValueError("La falla debe tener al menos 5 caracteres.")
        if len(v) > 200:
            raise ValueError("La falla no puede superar los 200 caracteres.")
        if re.search(r"[<>{};]", v):
            raise ValueError("Caracteres no permitidos.")
        return v.capitalize()

    @field_validator("costo_estimado")
    @classmethod
    def costo_valido(cls, v):
        if v is None:
            return v
        if v < 0:
            raise ValueError("El costo no puede ser negativo.")
        return round(v, 2)

    @model_validator(mode="after")
    def al_menos_un_campo(self):
        campos = [self.id_vehiculo, self.falla, self.descripcion_detallada,
                  self.estado, self.prioridad, self.costo_estimado]
        if all(v is None for v in campos):
            raise ValueError("Debes enviar al menos un campo para actualizar.")
        return self


class OrdenResponse(OrdenBase):
    id_orden: int

    class Config:
        from_attributes = True