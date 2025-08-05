import psycopg2
from tabulate import tabulate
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

def fetch_estado_actual():
    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, estado_actual FROM casos ORDER BY id")
            rows = cur.fetchall()
            headers = [desc[0] for desc in cur.description]
    return headers, rows

def fetch_casos_con_asignacion():
    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT c.id, c.estado_actual, c.abogado_id, a.nombre as abogado_nombre
                FROM casos c
                LEFT JOIN abogados a ON c.abogado_id = a.id
                ORDER BY c.id
            """)
            rows = cur.fetchall()
            headers = [desc[0] for desc in cur.description]
    return headers, rows

def fetch_abogados_estado():
    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, nombre, estado, carga_actual_minutos, casos_asignados_hoy
                FROM abogados
                ORDER BY id
            """)
            rows = cur.fetchall()
            headers = [desc[0] for desc in cur.description]
    return headers, rows

def print_table(headers, rows):
    print(tabulate(rows, headers=headers, tablefmt="grid"))

if __name__ == "__main__":
    print("\n" + "="*60)
    print("RESULTADOS DEL PROCESO DE ASIGNACIÓN")
    print("="*60)
    
    print("\n1. ESTADO ACTUAL DE LOS CASOS:")
    headers, rows = fetch_estado_actual()
    print_table(headers, rows)
    
    print("\n2. CASOS CON ASIGNACIÓN DE ABOGADOS:")
    headers, rows = fetch_casos_con_asignacion()
    print_table(headers, rows)
    
    print("\n3. ESTADO DE LOS ABOGADOS:")
    headers, rows = fetch_abogados_estado()
    print_table(headers, rows)