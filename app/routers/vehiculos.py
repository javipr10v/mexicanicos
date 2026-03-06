from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.services import vehiculo_service
from app.schemas.vehiculo import VehiculoCreate, VehiculoUpdate, VehiculoResponse

router = APIRouter(prefix="/vehiculos", tags=["Vehiculos"])

@router.get("/", response_model=List[VehiculoResponse])
def listar_vehiculos(db: Session = Depends(get_db)):
    """Obtener todos los vehiculos registrados."""
    return vehiculo_service.obtener_todos(db)

@router.get("/{vehiculo_id}", response_model=VehiculoResponse)
def obtener_vehiculo(vehiculo_id: int, db: Session = Depends(get_db)):
    """Obtener un vehiculo por su ID."""
    return vehiculo_service.obtener_por_id(db, vehiculo_id)

@router.get("/cliente/{cliente_id}", response_model=List[VehiculoResponse])
def vehiculos_por_cliente(cliente_id: int, db: Session = Depends(get_db)):
    """Obtener todos los vehiculos de un cliente."""
    return vehiculo_service.obtener_por_cliente(db, cliente_id)

@router.post("/", response_model=VehiculoResponse, status_code=201)
def crear_vehiculo(data: VehiculoCreate, db: Session = Depends(get_db)):
    """Registrar un nuevo vehiculo."""
    return vehiculo_service.crear(db, data)

@router.put("/{vehiculo_id}", response_model=VehiculoResponse)
def actualizar_vehiculo(vehiculo_id: int, data: VehiculoUpdate, db: Session = Depends(get_db)):
    """Actualizar los datos de un vehiculo."""
    return vehiculo_service.actualizar(db, vehiculo_id, data)

@router.delete("/{vehiculo_id}")
def eliminar_vehiculo(vehiculo_id: int, db: Session = Depends(get_db)):
    """Eliminar un vehiculo por su ID."""
    return vehiculo_service.eliminar(db, vehiculo_id)