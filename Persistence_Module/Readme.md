## Se necesita postgres 
docker run -d -p 5432:5432 --name postgres -e POSTGRES_PASSWORD=12345 postgres

docker exec -it postgres /bin/bash


## CREAR BASE DE DATOS

### Tabla casos

CREATE TABLE IF NOT EXISTS casos (
    --transaction_id        VARCHAR(50) PRIMARY KEY,            
    id        VARCHAR(50) PRIMARY KEY,         --trasaction_id
    ruta_proceso          VARCHAR(10) NOT NULL,                 
    estado_actual         VARCHAR(30) NOT NULL,                 
    datos_ciudadano       JSONB,                                
    origen_fuente         VARCHAR(20),                          
    timestamp_creacion    TIMESTAMP NOT NULL,                   
    timestamp_asignacion  TIMESTAMP,                                
    abogado_id            VARCHAR(20),                          
    tiempo_estimado       INTEGER,                              
    respuesta_preparada   TEXT,                                 
    archivos_evidencia    JSONB,                                
    created_at            TIMESTAMP DEFAULT now(),              
    updated_at            TIMESTAMP,                            
    CONSTRAINT fk_abogado_asignado
        FOREIGN KEY (abogado_id)
        REFERENCES abogados(abogado_id)
        ON DELETE SET NULL                                     
);

#### Considerar posibles índices en cédula ciudadanía nombre u fecha en jsonb 
#### ¿qué pasa si se elimina el abogado que hace la referencia? Por ahora se setea en nulo ## todo

### Tabla bitacora_eventos

CREATE TABLE IF NOT EXISTS bitacora_eventos (
    id           SERIAL PRIMARY KEY,                     
    transaction_id      VARCHAR(50) NOT NULL,                   
    componente          VARCHAR(50),                            
    accion              VARCHAR(100),                           
    timestamp           TIMESTAMP NOT NULL,                     
    resultado           VARCHAR(20),                            
    detalles            JSONB,                                   
    archivo_evidencia   VARCHAR(500),                          
    tiempo_ejecucion_ms INTEGER,                                
    created_at          TIMESTAMP DEFAULT now(),                
    updated_at          TIMESTAMP,                              
    CONSTRAINT fk_transaction
        FOREIGN KEY (transaction_id)
        REFERENCES casos(transaction_id)
        ON DELETE CASCADE                                     
);
### ¿Qué pasa si se elimina el caso? Se elimina todos los eventos asociados
#### Posible indice en transaction_id

### Tabla abogados

CREATE TABLE IF NOT EXISTS abogados (
    id           VARCHAR(20) PRIMARY KEY,               
    nombre               VARCHAR(100) NOT NULL,                 
    email                VARCHAR(100) UNIQUE NOT NULL,         
    estado               VARCHAR(20) NOT NULL,                 
    carga_actual_minutos INTEGER,                               
    casos_asignados_hoy  INTEGER,                               
    ultima_asignacion    TIMESTAMP,                            
    created_at           TIMESTAMP DEFAULT now(),              
    updated_at           TIMESTAMP                             
);

## Tabla sistema_estado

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

## Tabla metricas_diarias

CREATE TABLE IF NOT EXISTS metricas_diarias (
    fecha                DATE NOT NULL,                         
    ruta                 VARCHAR(10) NOT NULL,                  
    casos_procesados     INTEGER,                               
    casos_exitosos       INTEGER,                               
    casos_con_errores    INTEGER,                               
    tiempo_promedio_min  INTEGER,                               
    sistemas_mas_lentos  JSONB,                                 
    created_at           TIMESTAMP DEFAULT now(),               
    updated_at           TIMESTAMP ,  
    PRIMARY KEY (fecha, ruta)                           
);


## Insert test

INSERT INTO abogados (abogado_id, nombre, email, estado, carga_actual_minutos, casos_asignados_hoy, ultima_asignacion)
VALUES 
('A001', 'María González', 'maria.gonzalez@ejemplo.com', 'activo', 90, 3, NOW()),
('A002', 'Juan Pérez', 'juan.perez@ejemplo.com', 'activo', 45, 2, NOW()),
('A003', 'Lucía Herrera', 'lucia.herrera@ejemplo.com', 'inactivo', 0, 0, NULL);

INSERT INTO casos (
    transaction_id, ruta_proceso, estado_actual, datos_ciudadano, origen_fuente,
    timestamp_creacion, timestamp_asignacion, abogado_id, tiempo_estimado,
    respuesta_preparada, archivos_evidencia
)
VALUES 
('TX1001', 'RP01', 'en_proceso', '{"nombre":"Carlos Soto","rut":"12345678-9"}', 'portal_web',
 NOW() - INTERVAL '2 days', NOW() - INTERVAL '1 day', 'A001', 120, 'Respuesta preliminar lista.', '{"doc1":"evidencia1.pdf"}'),

('TX1002', 'RP02', 'pendiente', '{"nombre":"Ana Ruiz","rut":"98765432-1"}', 'correo',
 NOW() - INTERVAL '1 day', NULL, NULL, 60, NULL, NULL);


 INSERT INTO bitacora_eventos (
    transaction_id, componente, accion, timestamp, resultado, detalles, archivo_evidencia, tiempo_ejecucion_ms
)
VALUES 
('TX1001', 'validador_doc', 'Validación inicial', NOW() - INTERVAL '1 day', 'éxito', '{"validez":"ok"}', 'validez_TX1001.pdf', 120),
('TX1001', 'asignador', 'Asignación automática', NOW() - INTERVAL '20 hours', 'éxito', '{"abogado_id":"A001"}', NULL, 85),
('TX1002', 'verificador', 'Revisión preliminar', NOW() - INTERVAL '5 hours', 'error', '{"motivo":"faltan documentos"}', NULL, 150);

INSERT INTO sistema_estado (
    sistema_id, nombre_sistema, ubicacion, estado_actual, ultima_consulta, errores_consecutivos, tiempo_respuesta_s
)
VALUES 
('SYS001', 'Validador de Documentos', 'SCL', 'activo', NOW(), 0, 1),
('SYS002', 'Asignador de Casos', 'STGO', 'degradado', NOW() - INTERVAL '10 minutes', 2, 5),
('SYS003', 'Generador de Respuestas', 'SCL', 'inactivo', NOW() - INTERVAL '1 hour', 5, NULL);

INSERT INTO metricas_diarias (
    fecha, ruta, casos_procesados, casos_exitosos, casos_con_errores, tiempo_promedio_min, sistemas_mas_lentos
)
VALUES 
(CURRENT_DATE - INTERVAL '1 day', 'RP01', 12, 10, 2, 35, '{"sistemas":["Asignador de Casos"]}'),
(CURRENT_DATE, 'RP02', 8, 5, 3, 42, '{"sistemas":["Generador de Respuestas","Validador de Documentos"]}');



### Pruebas 

#### metricas_diarias

#### Configuracion

```
from Persistence_Module.db_factory import CRUDFactory
from Persistence_Module.db_config import DBConfig

# se configura la conexión y con los nombres del crud base
config = DBConfig(
    host="localhost",
    port=5432,
    database="postgres",
    user="postgres",
    password="12345"
)

nombre_tabla = CRUDFactory.get_crud("nombre_tabla", config)
```

##### Conseguir todos los elementos de una tabla

Args: no requiere

def get_all():
    return abogados.get_all()


return: lista de tupla

##### Conseguir elemento por id

Args: identificador

def get(identificador):
    return nombre_tabla.get_by_id(identificador)

return: tupla

##### Insertar en tabla

Args: data dict

def create(data):
    return nombre_tabla.insert(data)

return tupla

##### Update en tabla

Args: - id list, str 
        - id_column list,str
        - data dict

def update(id, id_column, data):
    return nombre_tabla.update(id, id_column, data)

return tupla

##### Delete en tabla

Args: - id list, str 
        - id_column list,str

def delete(id, id_columns):
    return abogados.delete(id, id_column)

return tupla