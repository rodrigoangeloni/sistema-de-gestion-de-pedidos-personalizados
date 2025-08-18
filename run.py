import typer
from alembic.config import Config
from alembic import command
import uvicorn
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = typer.Typer()

@app.command()
def db_migrate(message: str):
    """Genera una nueva migración de base de datos con Alembic."""
    alembic_cfg = Config("alembic.ini")
    typer.echo(f"Generando migración: {message}")
    command.revision(alembic_cfg, message=message, autogenerate=True)
    typer.echo("Migración generada exitosamente.")

@app.command()
def db_upgrade(revision: str = "head"):
    """Aplica las migraciones de la base de datos."""
    alembic_cfg = Config("alembic.ini")
    typer.echo(f"Aplicando migraciones hasta la revisión: {revision}")
    command.upgrade(alembic_cfg, revision)
    typer.echo("Migraciones aplicadas exitosamente.")

@app.command()
def run_api(host: str = "127.0.0.1", port: int = 8000, reload: bool = True, log_level: str = "info"):
    """Inicia el servidor de la API con Uvicorn."""
    typer.echo(f"Iniciando servidor en http://{host}:{port}")
    uvicorn.run(
        "src.api:app",
        host=host,
        port=port,
        reload=reload,
        log_level=log_level,
    )

@app.command()
def run_desktop():
    """Inicia la aplicación de escritorio."""
    typer.echo("Iniciando aplicación de escritorio...")
    # Importar y ejecutar la aplicación de escritorio
    from src.main import main as desktop_main
    desktop_main()

if __name__ == "__main__":
    app()