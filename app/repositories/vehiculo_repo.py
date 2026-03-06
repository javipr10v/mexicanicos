from sqlalchemy.orm import Session
from app.models.vehiculo import Vehiculo
from app.schemas.vehiculo import VehiculoCreate, VehiculoUpdate

def get_all(db: Session):
    return db.query(Vehiculo).all()

def get_by_id(db: Session, vehiculo_id: int):
    return db.query(Vehiculo).filter(Vehiculo.id_vehiculo == vehiculo_id).first()

def get_by_cliente(db: Session, cliente_id: int):
    return db.query(Vehiculo).filter(Vehiculo.cliente_id == cliente_id).all()

def get_by_placa(db: Session, placa: str):
    return db.query(Vehiculo).filter(Vehiculo.placa == placa).first()

def create(db: Session, data: VehiculoCreate):
    nuevo = Vehiculo(**data.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def update(db: Session, vehiculo_id: int, data: VehiculoUpdate):
    vehiculo = get_by_id(db, vehiculo_id)
    if not vehiculo:
        return None
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(vehiculo, key, value)
    db.commit()
    db.refresh(vehiculo)
    return vehiculo

def delete(db: Session, vehiculo_id: int):
    vehiculo = get_by_id(db, vehiculo_id)
    if not vehiculo:
        return None
    db.delete(vehiculo)
    db.commit()
    return vehiculo