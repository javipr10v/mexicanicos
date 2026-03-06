import enum
from sqlalchemy import Column, Integer, String, Float, ForeignKey, Enum as SAEnum
from sqlalchemy.orm import relationship
from app.database import Base

class EstadoOrden(str, enum.Enum):
    PENDIENTE  = "pendiente"
    EN_PROCESO = "en_proceso"
    COMPLETADA = "completada"
    CANCELADA  = "cancelada"

class PrioridadOrden(str, enum.Enum):
    BAJA    = "baja"
    MEDIA   = "media"
    ALTA    = "alta"
    URGENTE = "urgente"

class OrdenServicio(Base):
    __tablename__ = "ordenes_servicio"

    id_orden              = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_vehiculo           = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    falla                 = Column(String(200), nullable=False)
    descripcion_detallada = Column(String(1000), nullable=True)
    estado                = Column(SAEnum(EstadoOrden), default=EstadoOrden.PENDIENTE, nullable=False)
    prioridad             = Column(SAEnum(PrioridadOrden), default=PrioridadOrden.MEDIA, nullable=False)
    costo_estimado        = Column(Float, nullable=True)

    vehiculo = relationship("Vehiculo", back_populates="ordenes")