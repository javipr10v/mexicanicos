from sqlalchemy.orm import Session
from app.models.orden_servicio import OrdenServicio
from app.schemas.orden_servicio import OrdenCreate, OrdenUpdate

def get_all(db: Session):
    return db.query(OrdenServicio).all()

def get_by_id(db: Session, orden_id: int):
    return db.query(OrdenServicio).filter(OrdenServicio.id_orden == orden_id).first()

def get_by_vehiculo(db: Session, vehiculo_id: int):
    return db.query(OrdenServicio).filter(OrdenServicio.id_vehiculo == vehiculo_id).all()

def get_by_estado(db: Session, estado: str):
    return db.query(OrdenServicio).filter(OrdenServicio.estado == estado).all()

def get_by_prioridad(db: Session, prioridad: str):
    return db.query(OrdenServicio).filter(OrdenServicio.prioridad == prioridad).all()

def create(db: Session, data: OrdenCreate):
    nueva = OrdenServicio(**data.model_dump())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

def update(db: Session, orden_id: int, data: OrdenUpdate):
    orden = get_by_id(db, orden_id)
    if not orden:
        return None
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(orden, key, value)
    db.commit()
    db.refresh(orden)
    return orden

def delete(db: Session, orden_id: int):
    orden = get_by_id(db, orden_id)
    if not orden:
        return None
    db.delete(orden)
    db.commit()
    return orden