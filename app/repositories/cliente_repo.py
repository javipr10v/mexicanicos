from sqlalchemy.orm import Session
from app.models.cliente import Cliente
from app.schemas.cliente import ClienteCreate, ClienteUpdate

def get_all(db: Session):
    return db.query(Cliente).all()

def get_by_id(db: Session, cliente_id: int):
    return db.query(Cliente).filter(Cliente.id_cliente == cliente_id).first()

def get_by_email(db: Session, email: str):
    return db.query(Cliente).filter(Cliente.email == email).first()

def create(db: Session, data: ClienteCreate):
    nuevo = Cliente(**data.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def update(db: Session, cliente_id: int, data: ClienteUpdate):
    cliente = get_by_id(db, cliente_id)
    if not cliente:
        return None
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(cliente, key, value)
    db.commit()
    db.refresh(cliente)
    return cliente

def delete(db: Session, cliente_id: int):
    cliente = get_by_id(db, cliente_id)
    if not cliente:
        return None
    db.delete(cliente)
    db.commit()
    return cliente