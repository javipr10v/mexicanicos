import re
from pydantic import BaseModel, field_validator, model_validator
from typing import Optional

MARCAS_VALIDAS = {
    "toyota", "honda", "ford", "chevrolet", "nissan", "volkswagen",
    "hyundai", "kia", "mazda", "subaru", "mitsubishi", "suzuki",
    "jeep", "dodge", "ram", "chrysler", "bmw", "mercedes-benz",
    "audi", "volvo", "tesla", "gmc", "buick", "cadillac", "acura",
    "infiniti", "lexus", "lincoln", "porsche", "fiat", "alfa romeo",
    "seat", "skoda", "renault", "peugeot", "citroen", "opel",
    "mini", "land rover", "jaguar"
}

AÑO_MIN = 1950
AÑO_MAX = 2026


def limpiar_texto(valor: str, campo: str, min_len=2, max_len=80) -> str:
    valor = valor.strip()
    if len(valor) < min_len:
        raise ValueError(f"El campo '{campo}' debe tener al menos {min_len} caracteres.")
    if len(valor) > max_len:
        raise ValueError(f"El campo '{campo}' no puede superar los {max_len} caracteres.")
    if not re.fullmatch(r"[a-zA-Z0-9áéíóúÁÉÍÓÚüÜñÑ\s\-\.]+", valor):
        raise ValueError(f"El campo '{campo}' contiene caracteres no permitidos.")
    return valor.title()


class VehiculoBase(BaseModel):
    marca: str
    modelo: str
    anio: int
    placa: str
    cliente_id: int

    @field_validator("marca")
    @classmethod
    def marca_valida(cls, v):
        v = limpiar_texto(v, "marca", min_len=2, max_len=50)
        if v.lower() not in MARCAS_VALIDAS:
            raise ValueError(
                f"Marca '{v}' no reconocida. Verifica el nombre o contacta al administrador."
            )
        return v

    @field_validator("modelo")
    @classmethod
    def modelo_valido(cls, v):
        return limpiar_texto(v, "modelo", min_len=1, max_len=60)

    @field_validator("anio")
    @classmethod
    def anio_valido(cls, v):
        if v < AÑO_MIN or v > AÑO_MAX:
            raise ValueError(f"El año debe estar entre {AÑO_MIN} y {AÑO_MAX}.")
        return v

    @field_validator("placa")
    @classmethod
    def placa_valida(cls, v):
        v = v.strip().upper()
        if not re.fullmatch(r"[A-Z0-9\-]{5,10}", v):
            raise ValueError("Formato de placa inválido. Ejemplo: ABC-123 o ABC-1234.")
        return v

    @field_validator("cliente_id")
    @classmethod
    def cliente_id_positivo(cls, v):
        if v <= 0:
            raise ValueError("El ID del cliente debe ser un número positivo.")
        return v


class VehiculoCreate(VehiculoBase):
    pass


class VehiculoUpdate(BaseModel):
    marca: Optional[str] = None
    modelo: Optional[str] = None
    anio: Optional[int] = None
    placa: Optional[str] = None
    cliente_id: Optional[int] = None

    @field_validator("marca")
    @classmethod
    def marca_valida(cls, v):
        if v is None:
            return v
        v = limpiar_texto(v, "marca")
        if v.lower() not in MARCAS_VALIDAS:
            raise ValueError(f"Marca '{v}' no reconocida.")
        return v

    @field_validator("modelo")
    @classmethod
    def modelo_valido(cls, v):
        if v is None:
            return v
        return limpiar_texto(v, "modelo", min_len=1, max_len=60)

    @field_validator("anio")
    @classmethod
    def anio_valido(cls, v):
        if v is None:
            return v
        if v < AÑO_MIN or v > AÑO_MAX:
            raise ValueError(f"El año debe estar entre {AÑO_MIN} y {AÑO_MAX}.")
        return v

    @field_validator("placa")
    @classmethod
    def placa_valida(cls, v):
        if v is None:
            return v
        v = v.strip().upper()
        if not re.fullmatch(r"[A-Z0-9\-]{5,10}", v):
            raise ValueError("Formato de placa inválido.")
        return v

    @field_validator("cliente_id")
    @classmethod
    def cliente_id_positivo(cls, v):
        if v is None:
            return v
        if v <= 0:
            raise ValueError("El ID del cliente debe ser un número positivo.")
        return v

    @model_validator(mode="after")
    def al_menos_un_campo(self):
        if all(v is None for v in [self.marca, self.modelo, self.anio, self.placa, self.cliente_id]):
            raise ValueError("Debes enviar al menos un campo para actualizar.")
        return self


class VehiculoResponse(VehiculoBase):
    id_vehiculo: int

    class Config:
        from_attributes = True