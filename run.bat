@echo off
echo ======================================================
echo  SCRIPT DE INICIO - SISTEMA DE GESTION DE PEDIDOS
echo ======================================================
echo.

REM --- Paso 1: Verificar e instalar dependencias ---
echo [1/2] Verificando e instalando dependencias desde requirements.txt...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo ERROR: No se pudieron instalar las dependencias.
    echo Por favor, verifica tu instalacion de Python y pip.
    pause
    exit /b %errorlevel%
)
echo Dependencias instaladas y/o actualizadas correctamente.
echo.

REM --- Paso 2: Ejecutar la aplicacion de escritorio ---
echo [2/2] Iniciando la aplicacion de escritorio...
echo.
python run.py run-desktop

echo.
echo La aplicacion se ha cerrado.
