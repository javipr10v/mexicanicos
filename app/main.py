from fastapi import FastAPI
from app.database import Base, engine

# Importar TODOS los modelos para que SQLAlchemy los registre
from app.models import cliente, vehiculo, orden_servicio

# Este es el script de base de datos — crea todas las tablas automáticamente
Base.metadata.create_all(bind=engine)

from app.routers import clientes, vehiculos, ordenes

app = FastAPI(
    title="🔧 MEXICANICOS API",
    description="Sistema CRUD para Taller Mecánico",
    version="1.0.0"
)

app.include_router(clientes.router)
app.include_router(vehiculos.router)
app.include_router(ordenes.router)

@app.get("/")
def root():
    return {"mensaje": "¡Bienvenido a MEXICANICOS API! 🔧🇲🇽"}