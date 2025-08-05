@echo off
SETLOCAL ENABLEDELAYEDEXPANSION

:: Ruta base
SET BASE_DIR=%~dp0
cd /d %BASE_DIR%

:: Nombre del entorno
SET VENV_DIR=vScrap_Testing

echo ========================================
echo    INICIANDO PROCESO DE TESTING
echo ========================================

:: Crear entorno si no existe
IF NOT EXIST %VENV_DIR% (
    echo [INFO] Creando entorno virtual...
    python -m venv %VENV_DIR%
)

:: Activar entorno
call %VENV_DIR%\Scripts\activate.bat

:: Instalar requisitos
echo [INFO] Instalando requerimientos...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ========================================
echo    PASO 1: LIMPIANDO BASE DE DATOS
echo ========================================
echo [INFO] Limpiando tablas existentes...
python tests\clean_database.py
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Fallo al limpiar la base de datos
    goto :error_exit
)

echo.
echo ========================================
echo    PASO 2: CREANDO BASE DE DATOS
echo ========================================
echo [INFO] Creando tablas en la base de datos...
python tests\create_database.py
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Fallo al crear la base de datos
    goto :error_exit
)

echo.
echo ========================================
echo    PASO 3: INSERTANDO DATOS DE PRUEBA
echo ========================================
echo [INFO] Insertando abogados de prueba...
python tests\insert_data_agents.py
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Fallo al insertar abogados
    goto :error_exit
)

echo [INFO] Insertando casos de prueba...
python tests\insert_data_cases.py
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Fallo al insertar casos
    goto :error_exit
)

echo.
echo ========================================
echo    PASO 4: EJECUTANDO PROCESO PRINCIPAL
echo ========================================
echo [INFO] Ejecutando automatización de asignación...
python main.py
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Fallo al ejecutar el proceso principal
    goto :error_exit
)

echo.
echo ========================================
echo    PASO 5: MOSTRANDO RESULTADOS
echo ========================================
echo [INFO] Mostrando estado final de las tablas...
python tests\view_tables.py
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Fallo al mostrar resultados
    goto :error_exit
)

echo.
echo ========================================
echo    PROCESO DE TESTING COMPLETADO
echo ========================================
echo [EXITOSO] Todos los pasos se ejecutaron correctamente
goto :end

:error_exit
echo.
echo ========================================
echo    ERROR EN EL PROCESO DE TESTING
echo ========================================
echo [ERROR] El proceso se detuvo debido a un error
echo [INFO] Revisa los mensajes anteriores para más detalles

:end
echo.
echo [FINALIZADO] Presiona una tecla para cerrar...
pause >nul 