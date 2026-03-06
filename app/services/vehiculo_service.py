from sqlalchemy.orm import Session
from app.repositories import vehiculo_repo, cliente_repo
from app.schemas.vehiculo import VehiculoCreate, VehiculoUpdate
from fastapi import HTTPException

def obtener_todos(db: Session):
    return vehiculo_repo.get_all(db)

def obtener_por_id(db: Session, vehiculo_id: int):
    v = vehiculo_repo.get_by_id(db, vehiculo_id)
    if not v:
        raise HTTPException(status_code=404, detail="Vehiculo no encontrado.")
    return v

def obtener_por_cliente(db: Session, cliente_id: int):
    return vehiculo_repo.get_by_cliente(db, cliente_id)

def crear(db: Session, data: VehiculoCreate):
    # Verificar que el cliente exista
    cliente = cliente_repo.get_by_id(db, data.cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado para asignar el vehiculo.")
    # Verificar que la placa no esté duplicada
    existente = vehiculo_repo.get_by_placa(db, data.placa)
    if existente:
        raise HTTPException(status_code=400, detail=f"Ya existe un vehiculo registrado con la placa '{data.placa}'.")
    return vehiculo_repo.create(db, data)

def actualizar(db: Session, vehiculo_id: int, data: VehiculoUpdate):
    # Si se manda nueva placa, verificar que no esté en uso por otro vehículo
    if data.placa:
        existente = vehiculo_repo.get_by_placa(db, data.placa)
        if existente and existente.id_vehiculo != vehiculo_id:
            raise HTTPException(status_code=400, detail=f"La placa '{data.placa}' ya esta registrada en otro vehiculo.")
    v = vehiculo_repo.update(db, vehiculo_id, data)
    if not v:
        raise HTTPException(status_code=404, detail="Vehiculo no encontrado.")
    return v

def eliminar(db: Session, vehiculo_id: int):
    v = vehiculo_repo.delete(db, vehiculo_id)
    if not v:
        raise HTTPException(status_code=404, detail="Vehiculo no encontrado.")
    return {"mensaje": f"Vehiculo con ID {vehiculo_id} eliminado correctamente."}