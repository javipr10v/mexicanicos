from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.services import orden_service
from app.schemas.orden_servicio import OrdenCreate, OrdenUpdate, OrdenResponse, EstadoOrden, PrioridadOrden

router = APIRouter(prefix="/ordenes", tags=["Órdenes de Servicio"])

@router.get("/", response_model=List[OrdenResponse])
def listar_ordenes(db: Session = Depends(get_db)):
    """Obtener todas las órdenes de servicio."""
    return orden_service.obtener_todas(db)

@router.get("/{orden_id}", response_model=OrdenResponse)
def obtener_orden(orden_id: int, db: Session = Depends(get_db)):
    """Obtener una orden por su ID."""
    return orden_service.obtener_por_id(db, orden_id)

@router.get("/vehiculo/{vehiculo_id}", response_model=List[OrdenResponse])
def ordenes_por_vehiculo(vehiculo_id: int, db: Session = Depends(get_db)):
    """Obtener todas las órdenes de un vehículo."""
    return orden_service.obtener_por_vehiculo(db, vehiculo_id)

@router.get("/estado/{estado}", response_model=List[OrdenResponse])
def ordenes_por_estado(estado: EstadoOrden, db: Session = Depends(get_db)):
    """Filtrar órdenes por estado: pendiente, en_proceso, completada, cancelada."""
    return orden_service.obtener_por_estado(db, estado)

@router.get("/prioridad/{prioridad}", response_model=List[OrdenResponse])
def ordenes_por_prioridad(prioridad: PrioridadOrden, db: Session = Depends(get_db)):
    """Filtrar órdenes por prioridad: baja, media, alta, urgente."""
    return orden_service.obtener_por_prioridad(db, prioridad)

@router.post("/", response_model=OrdenResponse, status_code=201)
def crear_orden(data: OrdenCreate, db: Session = Depends(get_db)):
    """Crear una nueva orden de servicio."""
    return orden_service.crear(db, data)

@router.put("/{orden_id}", response_model=OrdenResponse)
def actualizar_orden(orden_id: int, data: OrdenUpdate, db: Session = Depends(get_db)):
    """Actualizar una orden de servicio."""
    return orden_service.actualizar(db, orden_id, data)

@router.delete("/{orden_id}")
def eliminar_orden(orden_id: int, db: Session = Depends(get_db)):
    """Eliminar una orden de servicio."""
    return orden_service.eliminar(db, orden_id)