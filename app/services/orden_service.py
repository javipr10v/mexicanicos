from sqlalchemy.orm import Session
from app.repositories import orden_repo, vehiculo_repo
from app.schemas.orden_servicio import OrdenCreate, OrdenUpdate, EstadoOrden, PrioridadOrden
from fastapi import HTTPException

def obtener_todas(db: Session):
    return orden_repo.get_all(db)

def obtener_por_id(db: Session, orden_id: int):
    o = orden_repo.get_by_id(db, orden_id)
    if not o:
        raise HTTPException(status_code=404, detail="Orden de servicio no encontrada.")
    return o

def obtener_por_vehiculo(db: Session, vehiculo_id: int):
    return orden_repo.get_by_vehiculo(db, vehiculo_id)

def obtener_por_estado(db: Session, estado: EstadoOrden):
    return orden_repo.get_by_estado(db, estado)

def obtener_por_prioridad(db: Session, prioridad: PrioridadOrden):
    return orden_repo.get_by_prioridad(db, prioridad)

def crear(db: Session, data: OrdenCreate):
    # Verificar que el vehículo exista
    v = vehiculo_repo.get_by_id(db, data.id_vehiculo)
    if not v:
        raise HTTPException(status_code=404, detail="Vehiculo no encontrado para crear la orden.")
    return orden_repo.create(db, data)

def actualizar(db: Session, orden_id: int, data: OrdenUpdate):
    # Si se cambia el vehículo, verificar que exista
    if data.id_vehiculo:
        v = vehiculo_repo.get_by_id(db, data.id_vehiculo)
        if not v:
            raise HTTPException(status_code=404, detail="El vehiculo indicado no existe.")
    o = orden_repo.update(db, orden_id, data)
    if not o:
        raise HTTPException(status_code=404, detail="Orden de servicio no encontrada.")
    return o

def eliminar(db: Session, orden_id: int):
    o = orden_repo.delete(db, orden_id)
    if not o:
        raise HTTPException(status_code=404, detail="Orden de servicio no encontrada.")
    return {"mensaje": f"Orden con ID {orden_id} eliminada correctamente."}