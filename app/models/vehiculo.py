from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Vehiculo(Base):
    __tablename__ = "vehiculos"

    id_vehiculo = Column(Integer, primary_key=True, index=True, autoincrement=True)
    marca       = Column(String(50), nullable=False)
    modelo      = Column(String(60), nullable=False)
    anio        = Column(Integer, nullable=False)
    placa       = Column(String(10), unique=True, nullable=False, index=True)
    cliente_id  = Column(Integer, ForeignKey("clientes.id_cliente"), nullable=False)

    cliente = relationship("Cliente", back_populates="vehiculos")
    ordenes = relationship("OrdenServicio", back_populates="vehiculo", cascade="all, delete-orphan")