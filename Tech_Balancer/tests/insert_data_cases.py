import psycopg2
from datetime import datetime, timedelta
import json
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

casos = [
    {
        "id": "CASO1",
        "ruta_proceso": "RP01",
        "estado_actual": "PENDIENTE",
        "datos_ciudadano": {"nombre": "Carlos Soto", "rut": "12345678-9"},
        "origen_fuente": "portal_web",
        "timestamp_creacion": datetime.now() - timedelta(days=1, hours=2),
        "timestamp_asignacion": None,
        "abogado_id": None,
        "tiempo_estimado": 120,
        "respuesta_preparada": "Respuesta preliminar lista.",
        "archivos_evidencia": {"doc1": "evidencia1.pdf"}
    },
    {
        "id": "CASO2",
        "ruta_proceso": "RP02",
        "estado_actual": "PENDIENTE",
        "datos_ciudadano": {"nombre": "Ana Ruiz", "rut": "98765432-1"},
        "origen_fuente": "correo",
        "timestamp_creacion": datetime.now() - timedelta(hours=10),
        "timestamp_asignacion": None,
        "abogado_id": None,
        "tiempo_estimado": 60,
        "respuesta_preparada": None,
        "archivos_evidencia": None
    },
    {
        "id": "CASO3",
        "ruta_proceso": "RP01",
        "estado_actual": "PENDIENTE",
        "datos_ciudadano": {"nombre": "Pedro Gutierrez", "rut": "33221144-5"},
        "origen_fuente": "portal_web",
        "timestamp_creacion": datetime.now() - timedelta(days=2),
        "timestamp_asignacion": None,
        "abogado_id": None,
        "tiempo_estimado": 90,
        "respuesta_preparada": None,
        "archivos_evidencia": {"doc2": "evidencia2.pdf"}
    }
]

def insert_casos():
    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cur:
            for caso in casos:
                cur.execute("""
                    INSERT INTO casos (
                        id, ruta_proceso, estado_actual, datos_ciudadano, origen_fuente,
                        timestamp_creacion, timestamp_asignacion, abogado_id, tiempo_estimado,
                        respuesta_preparada, archivos_evidencia
                    ) VALUES (%s, %s, %s, %s::jsonb, %s, %s, %s, %s, %s, %s, %s::jsonb)
                    ON CONFLICT (id) DO UPDATE
                        SET ruta_proceso=EXCLUDED.ruta_proceso, estado_actual=EXCLUDED.estado_actual,
                            datos_ciudadano=EXCLUDED.datos_ciudadano, origen_fuente=EXCLUDED.origen_fuente,
                            timestamp_creacion=EXCLUDED.timestamp_creacion, timestamp_asignacion=EXCLUDED.timestamp_asignacion,
                            abogado_id=EXCLUDED.abogado_id, tiempo_estimado=EXCLUDED.tiempo_estimado,
                            respuesta_preparada=EXCLUDED.respuesta_preparada, archivos_evidencia=EXCLUDED.archivos_evidencia
                """, (
                    caso["id"],
                    caso["ruta_proceso"],
                    caso["estado_actual"],
                    json.dumps(caso["datos_ciudadano"]) if caso["datos_ciudadano"] else None,
                    caso["origen_fuente"],
                    caso["timestamp_creacion"],
                    caso["timestamp_asignacion"],
                    caso["abogado_id"],
                    caso["tiempo_estimado"],
                    caso["respuesta_preparada"],
                    json.dumps(caso["archivos_evidencia"]) if caso["archivos_evidencia"] else None
                ))
        conn.commit()
    print("Casos de prueba insertados.")

if __name__ == "__main__":
    insert_casos()
