-- Tabla de abogados
CREATE TABLE IF NOT EXISTS abogados (
    id                     VARCHAR(20) PRIMARY KEY,               
    nombre                 VARCHAR(100) NOT NULL,                 
    email                  VARCHAR(100) UNIQUE NOT NULL,         
    estado                 VARCHAR(20) NOT NULL,                 
    carga_actual_minutos   INTEGER,                               
    casos_asignados_hoy    INTEGER,                               
    ultima_asignacion      TIMESTAMP,                            
    created_at             TIMESTAMP DEFAULT now(),              
    updated_at             TIMESTAMP                             
);

-- Tabla de casos
CREATE TABLE IF NOT EXISTS casos (         
    id                     VARCHAR(50) PRIMARY KEY,  
    ruta_proceso           VARCHAR(10) NOT NULL,                 
    estado_actual          VARCHAR(30) NOT NULL,                 
    datos_ciudadano        JSONB,                                
    origen_fuente          VARCHAR(20),                          
    timestamp_creacion     TIMESTAMP NOT NULL,                   
    timestamp_asignacion   TIMESTAMP,                                
    abogado_id             VARCHAR(20),                          
    tiempo_estimado        INTEGER,                              
    respuesta_preparada    TEXT,                                 
    archivos_evidencia     JSONB,                                
    created_at             TIMESTAMP DEFAULT now(),              
    updated_at             TIMESTAMP,                            
    CONSTRAINT fk_abogado_asignado
        FOREIGN KEY (abogado_id)
        REFERENCES abogados(id)
        ON DELETE SET NULL                                     
);

-- Tabla de bitácora de eventos
CREATE TABLE IF NOT EXISTS bitacora_eventos (
    id                    SERIAL PRIMARY KEY,                     
    transaction_id        VARCHAR(50) NOT NULL,                   
    componente            VARCHAR(50),                            
    accion                VARCHAR(100),                           
    timestamp             TIMESTAMP NOT NULL,                     
    resultado             VARCHAR(20),                            
    detalles              JSONB,                                   
    archivo_evidencia     VARCHAR(500),                          
    tiempo_ejecucion_ms   INTEGER,                                
    created_at            TIMESTAMP DEFAULT now(),                
    updated_at            TIMESTAMP,                              
    CONSTRAINT fk_transaction
        FOREIGN KEY (transaction_id)
        REFERENCES casos(id)
        ON DELETE CASCADE                                     
);

-- Tabla de estado del sistema
CREATE TABLE IF NOT EXISTS sistema_estado (
    sistema_id            VARCHAR(20) PRIMARY KEY,              
    nombre_sistema        VARCHAR(50) NOT NULL UNIQUE,          
    ubicacion             VARCHAR(20),                          
    estado_actual         VARCHAR(20),                          
    ultima_consulta       TIMESTAMP,                            
    errores_consecutivos  INTEGER,                              
    tiempo_respuesta_s    INTEGER,                              
    created_at            TIMESTAMP DEFAULT now(),              
    updated_at            TIMESTAMP                             
);

-- Tabla de métricas diarias
CREATE TABLE IF NOT EXISTS metricas_diarias (
    fecha                 DATE NOT NULL,                         
    ruta                  VARCHAR(10) NOT NULL,                  
    casos_procesados      INTEGER,                               
    casos_exitosos        INTEGER,                               
    casos_con_errores     INTEGER,                               
    tiempo_promedio_min   INTEGER,                               
    sistemas_mas_lentos   JSONB,                                 
    created_at            TIMESTAMP DEFAULT now(),               
    updated_at            TIMESTAMP ,  
    PRIMARY KEY (fecha, ruta)                           
);

-- Abogados
INSERT INTO abogados (id, nombre, email, estado, carga_actual_minutos, casos_asignados_hoy, ultima_asignacion)
VALUES 
('A001', 'Laura Gómez', 'laura.gomez@legal.cl', 'activo', 60, 3, NOW()),
('A002', 'Marco Rivas', 'marco.rivas@legal.cl', 'activo', 45, 2, NOW());

-- Casos
INSERT INTO casos (id, ruta_proceso, estado_actual, datos_ciudadano, origen_fuente, timestamp_creacion, abogado_id, tiempo_estimado)
VALUES
('C001', 'RP01', 'pendiente', '{"nombre": "Juan Pérez", "dni": "12345678-9"}', 'web', NOW(), 'A001', 30),
('C002', 'RP02', 'en_proceso', '{"nombre": "Ana Soto", "dni": "98765432-1"}', 'app', NOW(), 'A002', 45);

-- Bitácora de eventos
INSERT INTO bitacora_eventos (transaction_id, componente, accion, timestamp, resultado, detalles, archivo_evidencia, tiempo_ejecucion_ms)
VALUES
('C001', 'asignador', 'asignación automática', NOW(), 'exitoso', '{"mensaje": "Caso asignado correctamente"}', 'evidencia1.pdf', 120),
('C002', 'validador', 'validación de datos', NOW(), 'fallido', '{"error": "Datos incompletos"}', 'evidencia2.pdf', 300);

-- Estado del sistema
INSERT INTO sistema_estado (sistema_id, nombre_sistema, ubicacion, estado_actual, ultima_consulta, errores_consecutivos, tiempo_respuesta_s)
VALUES
('S001', 'Sistema Legal', 'Santiago', 'operativo', NOW(), 0, 2),
('S002', 'Sistema de Validación', 'Valparaíso', 'intermitente', NOW(), 2, 4);

-- Métricas diarias
INSERT INTO metricas_diarias (fecha, ruta, casos_procesados, casos_exitosos, casos_con_errores, tiempo_promedio_min, sistemas_mas_lentos)
VALUES
(CURRENT_DATE, 'RP01', 10, 8, 2, 25, '{"sistemas": ["Sistema de Validación"]}'),
(CURRENT_DATE, 'RP02', 5, 4, 1, 30, '{"sistemas": ["Sistema Legal"]}');
