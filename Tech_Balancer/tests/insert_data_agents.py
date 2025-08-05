
import psycopg2
from datetime import datetime, timedelta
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

abogados = [
    {
        "id": "A001",
        "nombre": "María González",
        "email": "maria.gonzalez@ejemplo.com",
        "estado": "activo",
        "carga_actual_minutos": 60,
        "casos_asignados_hoy": 2,
        "ultima_asignacion": datetime.now() - timedelta(hours=4)
    },
    {
        "id": "A002",
        "nombre": "Juan Pérez",
        "email": "juan.perez@ejemplo.com",
        "estado": "activo",
        "carga_actual_minutos": 45,
        "casos_asignados_hoy": 1,
        "ultima_asignacion": datetime.now() - timedelta(hours=6)
    },
    {
        "id": "A003",
        "nombre": "Lucía Herrera",
        "email": "lucia.herrera@ejemplo.com",
        "estado": "inactivo",
        "carga_actual_minutos": 0,
        "casos_asignados_hoy": 0,
        "ultima_asignacion": None
    },
    {
        "id": "A004",
        "nombre": "Pedro Suarez",
        "email": "pedro.suarez@ejemplo.com",
        "estado": "activo",
        "carga_actual_minutos": 10,
        "casos_asignados_hoy": 1,
        "ultima_asignacion": datetime.now() - timedelta(hours=8)
    }
]

def insert_abogados():
    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cur:
            for abg in abogados:
                cur.execute("""
                    INSERT INTO abogados (id, nombre, email, estado, carga_actual_minutos, casos_asignados_hoy, ultima_asignacion)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (id) DO UPDATE
                        SET nombre=EXCLUDED.nombre, email=EXCLUDED.email, estado=EXCLUDED.estado,
                            carga_actual_minutos=EXCLUDED.carga_actual_minutos, casos_asignados_hoy=EXCLUDED.casos_asignados_hoy,
                            ultima_asignacion=EXCLUDED.ultima_asignacion
                """, (
                    abg["id"],
                    abg["nombre"],
                    abg["email"],
                    abg["estado"],
                    abg["carga_actual_minutos"],
                    abg["casos_asignados_hoy"],
                    abg["ultima_asignacion"]
                ))
        conn.commit()
    print("Abogados de prueba insertados.")

if __name__ == "__main__":
    print("Iniciando inserción de abogados...")
    print(f"Configuración de DB: {DB_CONFIG}")
    try:
        insert_abogados()
        print("Proceso completado exitosamente.")
    except Exception as e:
        print(f"Error durante la inserción: {e}")
        import traceback
        traceback.print_exc()
