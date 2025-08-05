import psycopg2

# Parámetros de conexión
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "postgres",
    "user": "postgres",
    "password": "12345"
}

SQL_CREATE_ABOGADOS = """
CREATE TABLE IF NOT EXISTS abogados (
    id VARCHAR(20) PRIMARY KEY,               
    nombre VARCHAR(100) NOT NULL,                 
    email VARCHAR(100) UNIQUE NOT NULL,         
    estado VARCHAR(20) NOT NULL,                 
    carga_actual_minutos INTEGER,                               
    casos_asignados_hoy INTEGER,                               
    ultima_asignacion TIMESTAMP,                            
    created_at TIMESTAMP DEFAULT now(),              
    updated_at TIMESTAMP                             
);
"""

SQL_CREATE_CASOS = """
CREATE TABLE IF NOT EXISTS casos (
    id VARCHAR(50) PRIMARY KEY,        
    ruta_proceso VARCHAR(10) NOT NULL,                  
    estado_actual VARCHAR(30) NOT NULL,                  
    datos_ciudadano JSONB,                                
    origen_fuente VARCHAR(20),                          
    timestamp_creacion TIMESTAMP NOT NULL,                   
    timestamp_asignacion TIMESTAMP,                                
    abogado_id VARCHAR(20),                          
    tiempo_estimado INTEGER,                              
    respuesta_preparada TEXT,                                 
    archivos_evidencia JSONB,                                
    created_at TIMESTAMP DEFAULT now(),              
    updated_at TIMESTAMP,                            
    CONSTRAINT fk_abogado_asignado
        FOREIGN KEY (abogado_id)
        REFERENCES abogados(id)
        ON DELETE SET NULL                                     
);
"""

def crear_tablas():
    try:
        # Conectarse a la base de datos
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        # Crear tablas
        cur.execute(SQL_CREATE_ABOGADOS)
        cur.execute(SQL_CREATE_CASOS)
        conn.commit()

        print("¡Tablas creadas exitosamente!")

        cur.close()
        conn.close()

    except Exception as e:
        print(f"Error creando las tablas: {e}")

if __name__ == "__main__":
    crear_tablas()