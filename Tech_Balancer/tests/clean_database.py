import psycopg2
import sys
import os

# Agregar el directorio padre al path para poder importar config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import *

DB_CONFIG = {
    "host": DB_HOST,
    "port": DB_PORT,
    "database": DB_NAME,
    "user": DB_USER,
    "password": DB_PASSWORD
}

def clean_database():
    """Elimina las tablas existentes para limpiar la base de datos"""
    try:
        # Conectarse a la base de datos
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        print("Limpiando base de datos...")
        
        # Eliminar tablas en orden correcto (por las foreign keys)
        print("  - Eliminando tabla 'casos'...")
        cur.execute("DROP TABLE IF EXISTS casos CASCADE")
        
        print("  - Eliminando tabla 'abogados'...")
        cur.execute("DROP TABLE IF EXISTS abogados CASCADE")
        
        # Confirmar cambios
        conn.commit()
        
        print("¡Base de datos limpiada exitosamente!")
        print("Las tablas 'abogados' y 'casos' han sido eliminadas.")

        cur.close()
        conn.close()

    except Exception as e:
        print(f"Error limpiando la base de datos: {e}")
        raise

if __name__ == "__main__":
    clean_database() 