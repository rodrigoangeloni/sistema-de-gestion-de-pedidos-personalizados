@echo off
echo ======================================================
echo    SCRIPT DE COMPILACION - SISTEMA DE GESTION DE PEDIDOS
echo ======================================================
echo.

REM --- Paso 1: Verificar e instalar PyInstaller ---
echo [1/2] Verificando e instalando PyInstaller...
pip show pyinstaller >nul 2>&1
if %errorlevel% neq 0 (
    echo PyInstaller no encontrado. Instalando...
    pip install pyinstaller
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: No se pudo instalar PyInstaller.
        echo Por favor, verifica tu instalacion de Python y pip.
        pause
        exit /b %errorlevel%
    )
) else (
    echo PyInstaller ya esta instalado.
)
echo.

REM --- Paso 2: Compilar la aplicacion ---
echo [2/2] Compilando la aplicacion en un solo ejecutable...
echo Esto puede tardar unos minutos.
echo.
pyinstaller --onefile --windowed --name GestionPedidosApp --add-data "src;src" src/main.py

echo.
echo ======================================================
echo           PROCESO DE COMPILACION FINALIZADO
echo ======================================================
echo.
echo El ejecutable se encuentra en la carpeta 'dist'.
echo.
pause