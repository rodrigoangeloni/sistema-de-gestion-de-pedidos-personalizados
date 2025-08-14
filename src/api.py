from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.responses import HTMLResponse
from starlette.routing import Mount
from src.api_v1.routers import auth_router, cliente_router, producto_router, pedido_router, pago_router, analisis_router, reportes_router # Importar reportes_router

# Crear una instancia de la aplicación FastAPI
api = FastAPI(
    title="API de Gestión de Pedidos",
    description="API para interactuar con el sistema de gestión de pedidos.",
    version="1.0.0"
)

# Montar los archivos estáticos
api.mount("/static", StaticFiles(directory="static"), name="static")

@api.get("/", response_class=HTMLResponse, include_in_schema=False)
async def read_root():
    with open("static/index.html") as f:
        return HTMLResponse(content=f.read())

@api.get("/health", tags=["General"])
def health_check():
    """
    Endpoint de verificación de estado.
    Confirma que la API está en funcionamiento.
    """
    return {"status": "ok"}

# Incluir los routers de la API
api.include_router(auth_router.router, prefix="/api/v1")
api.include_router(cliente_router.router, prefix="/api/v1")
api.include_router(producto_router.router, prefix="/api/v1")
api.include_router(pedido_router.router, prefix="/api/v1")
api.include_router(pago_router.router, prefix="/api/v1")
api.include_router(analisis_router.router, prefix="/api/v1")
api.include_router(reportes_router.router, prefix="/api/v1") # Incluir reportes_router