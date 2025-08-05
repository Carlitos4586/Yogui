#!/usr/bin/env python3
"""
Script para listar todas las bases de datos disponibles
"""

import psycopg2

print("=== LISTANDO BASES DE DATOS ===")

try:
    # Conectar a la base de datos postgres
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="postgres",
        user="postgres",
        password="12345"
    )
    
    cursor = conn.cursor()
    
    # Listar todas las bases de datos
    cursor.execute("SELECT datname FROM pg_database WHERE datistemplate = false;")
    databases = cursor.fetchall()
    
    print("Bases de datos disponibles:")
    for db in databases:
        print(f"  - {db[0]}")
    
    # Buscar bases de datos que contengan "balanceador" (case insensitive)
    cursor.execute("SELECT datname FROM pg_database WHERE datistemplate = false AND LOWER(datname) LIKE '%balanceador%';")
    balanceador_dbs = cursor.fetchall()
    
    print(f"\nBases de datos que contienen 'balanceador':")
    for db in balanceador_dbs:
        print(f"  - {db[0]}")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc() 