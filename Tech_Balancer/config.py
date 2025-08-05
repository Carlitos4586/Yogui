# config.py

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Agregar el directorio raíz del proyecto al path para poder importar Utils
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from Utils.logger_config import setup_logger

logger = setup_logger("config")

def load_configuration():
    """Carga y valida toda la configuración del sistema"""
    try:
        # 1. Configurar rutas (BASE_DIR ya está definido arriba)
        DOTENV_PATH = BASE_DIR / ".env"
        
        logger.info(f"[config] Iniciando carga de configuración")
        
        # 2. Cargar variables de entorno
        if DOTENV_PATH.exists():
            load_dotenv(dotenv_path=DOTENV_PATH)
            logger.info(f"[config] Variables de entorno cargadas desde: {DOTENV_PATH}")
        else:
            logger.warning(f"[config] Archivo .env no encontrado, usando valores por defecto")

        # 3. Cargar variables de base de datos
        DB_HOST = os.getenv("DB_HOST", "localhost")
        DB_PORT = os.getenv("DB_PORT", "5432")
        DB_NAME = os.getenv("DB_NAME", "postgres")
        DB_USER = os.getenv("DB_USER", "postgres")
        DB_PASSWORD = os.getenv("DB_PASSWORD", "12345")

        # 4. Validar configuración crítica
        if not DB_PASSWORD:
            raise RuntimeError(f"DB_PASSWORD no configurada - revisa {DOTENV_PATH}")

        # 5. Configurar ruta de casos
        CASES_JSON_PATH = os.getenv(
            "CASES_JSON_PATH",
            str(Path(__file__).resolve().parent / "cases.json")
        )

        # 6. Validar archivo de casos
        cases_path = Path(CASES_JSON_PATH)
        if not cases_path.exists():
            logger.warning(f"[config] Archivo de casos no encontrado: {cases_path}")

        logger.info(f"[config] Configuración cargada exitosamente")
        logger.info(f"[config] Base de datos: {DB_HOST}:{DB_PORT}/{DB_NAME}")
        logger.info(f"[config] Archivo de casos: {CASES_JSON_PATH}")

        return {
            'DB_HOST': DB_HOST,
            'DB_PORT': DB_PORT,
            'DB_NAME': DB_NAME,
            'DB_USER': DB_USER,
            'DB_PASSWORD': DB_PASSWORD,
            'CASES_JSON_PATH': CASES_JSON_PATH
        }

    except Exception as e:
        logger.error(f"[config] Error al cargar configuración: {e}")
        raise

# Cargar configuración al importar el módulo
config = load_configuration()

# Variables globales para compatibilidad
DB_HOST = config['DB_HOST']
DB_PORT = config['DB_PORT']
DB_NAME = config['DB_NAME']
DB_USER = config['DB_USER']
DB_PASSWORD = config['DB_PASSWORD']
CASES_JSON_PATH = config['CASES_JSON_PATH']