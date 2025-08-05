# db.py

import psycopg2
from contextlib import contextmanager
from pathlib import Path
import sys
from config import *

# Agregar el directorio raíz del proyecto al path para poder importar Utils
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from Utils.logger_config import setup_logger

logger = setup_logger("db")

DB_CONFIG = {
    "host": DB_HOST,
    "port": DB_PORT,
    "database": DB_NAME,
    "user": DB_USER,
    "password": DB_PASSWORD
}

@contextmanager
def get_db_cursor():
    conn = None
    try:
        logger.info(f"[db] Abriendo conexión a la base de datos: {DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}")
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        yield cur
        conn.commit()
        logger.info("[db] Commit realizado exitosamente")
        cur.close()
        logger.info("[db] Cursor cerrado correctamente")
    except Exception as e:
        if conn:
            conn.rollback()
            logger.error(f"[db] Error. Rollback realizado. Detalle: {e}")
        else:
            logger.error(f"[db] Error sin conexión abierta. Detalle: {e}")
        raise
    finally:
        if conn:
            conn.close()
            logger.info("[db] Conexión cerrada correctamente")
