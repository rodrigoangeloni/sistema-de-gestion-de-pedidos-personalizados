import uvicorn

if __name__ == "__main__":
    print("Iniciando el servidor API en http://127.0.0.1:8000")
    # Al ejecutar desde el directorio raíz, la importación "src.api:api"
    # funcionará correctamente porque Python añadirá el directorio actual
    # al path, y podrá encontrar el paquete 'src'.
    uvicorn.run("src.api:api", host="127.0.0.1", port=8000, reload=True)