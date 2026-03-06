from sqlalchemy.orm import Session
from app.repositories import cliente_repo
from app.schemas.cliente import ClienteCreate, ClienteUpdate
from fastapi import HTTPException

def obtener_todos(db: Session):
    return cliente_repo.get_all(db)

def obtener_por_id(db: Session, cliente_id: int):
    cliente = cliente_repo.get_by_id(db, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado.")
    return cliente

def crear(db: Session, data: ClienteCreate):
    existente = cliente_repo.get_by_email(db, data.email)
    if existente:
        raise HTTPException(status_code=400, detail="Ya existe un cliente registrado con ese correo electrónico.")
    return cliente_repo.create(db, data)

def actualizar(db: Session, cliente_id: int, data: ClienteUpdate):
    if data.email:
        existente = cliente_repo.get_by_email(db, data.email)
        if existente and existente.id_cliente != cliente_id:
            raise HTTPException(status_code=400, detail="Ese correo electrónico ya está en uso por otro cliente.")
    cliente = cliente_repo.update(db, cliente_id, data)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado.")
    return cliente

def eliminar(db: Session, cliente_id: int):
    cliente = cliente_repo.delete(db, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado.")
    return {"mensaje": f"Cliente con ID {cliente_id} eliminado correctamente."}