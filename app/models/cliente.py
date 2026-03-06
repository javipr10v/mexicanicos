from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class Cliente(Base):
    __tablename__ = "clientes"

    id_cliente = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre     = Column(String(100), nullable=False)
    email      = Column(String(150), unique=True, nullable=False)
    telefono   = Column(String(20), nullable=True)

    vehiculos = relationship("Vehiculo", back_populates="cliente", cascade="all, delete-orphan")