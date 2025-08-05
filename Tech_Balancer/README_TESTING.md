# Testing - Tech Balancer

Este documento explica cómo ejecutar el proceso de testing completo para el sistema de balanceo de carga de casos legales.

## Prerrequisitos

### 1. **PostgreSQL** (Requerido)
- **Versión**: 12 o superior
- **Puerto**: 5432 (por defecto)
- **Base de datos**: `postgres`
- **Usuario**: `postgres`
- **Contraseña**: `12345` (configurable)

#### Instalación de PostgreSQL:
1. **Windows**: Descargar desde [postgresql.org](https://www.postgresql.org/download/windows/)
2. **Durante la instalación**:
   - Anotar la contraseña del usuario `postgres`
   - Mantener el puerto por defecto (5432)
   - Instalar pgAdmin (opcional, para gestión visual)

### 2. **Python** (Requerido)
- **Versión**: 3.8 o superior
- **Verificar instalación**: `python --version`

### 3. **Git** (Opcional)
- Para clonar el repositorio si no lo tienes descargado

## Configuración

### 1. **Variables de Entorno**
Crear un archivo `.env` en la raíz del proyecto con:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=12345
CASES_JSON_PATH=Tech_Balancer/cases.json
```

### 2. **Verificar PostgreSQL**
Asegúrate de que PostgreSQL esté ejecutándose:

```bash
# Windows (Servicios)
# Buscar "PostgreSQL" en Servicios y verificar que esté "En ejecución"

# O desde línea de comandos
psql -U postgres -h localhost
# Ingresar contraseña cuando solicite
```

## Ejecución del Testing

### **Método 1: Script Automático (Recomendado)**

1. **Navegar al directorio**:
   ```bash
   cd Tech_Balancer
   ```

2. **Ejecutar el script de testing**:
   ```bash
   ejecutar_test.bat
   ```

### **Método 2: Ejecución Manual**

Si prefieres ejecutar paso a paso:

```bash
# 1. Crear y activar entorno virtual
python -m venv vScrap_Testing
vScrap_Testing\Scripts\activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Limpiar base de datos
python tests\clean_database.py

# 4. Crear tablas
python tests\create_database.py

# 5. Insertar datos de prueba
python tests\insert_data_agents.py
python tests\insert_data_cases.py

# 6. Ejecutar proceso principal
python main.py

# 7. Ver resultados
python tests\view_tables.py
```

## 📊 ¿Qué hace el Testing?

### **Paso 1: Limpieza**
- Elimina las tablas `abogados` y `casos` existentes
- Garantiza un estado limpio para cada prueba

### **Paso 2: Creación de Base de Datos**
- Crea las tablas `abogados` y `casos` con la estructura correcta
- Establece las relaciones y constraints necesarias

### **Paso 3: Datos de Prueba**
- Inserta 4 abogados con diferentes estados y cargas
- Inserta 3 casos pendientes de asignación

### **Paso 4: Proceso de Asignación**
- Lee el archivo `cases.json` con los casos a procesar
- Aplica el algoritmo de balanceo de carga
- Asigna cada caso al abogado menos cargado

### **Paso 5: Resultados**
- Muestra el estado final de todos los casos
- Muestra las asignaciones realizadas
- Muestra el estado actual de los abogados

## Estructura de Archivos

```
Tech_Balancer/
├── ejecutar_test.bat          # Script principal de testing
├── main.py                    # Proceso principal de asignación
├── cases.json                 # Casos a procesar
├── requirements.txt           # Dependencias de Python
├── config.py                  # Configuración del sistema
├── tests/
│   ├── clean_database.py      # Limpia la base de datos
│   ├── create_database.py     # Crea las tablas
│   ├── insert_data_agents.py  # Inserta abogados de prueba
│   ├── insert_data_cases.py   # Inserta casos de prueba
│   └── view_tables.py         # Muestra resultados
└── core/
    └── agents.py              # Lógica de asignación
```

## Solución de Problemas

### **Error: "Connection refused"**
- Verificar que PostgreSQL esté ejecutándose
- Verificar puerto y credenciales en `.env`

### **Error: "Module not found"**
- Verificar que el entorno virtual esté activado
- Ejecutar `pip install -r requirements.txt`

### **Error: "Permission denied"**
- Ejecutar como administrador (Windows)
- Verificar permisos de PostgreSQL

### **Error: "File not found"**
- Verificar que estés en el directorio correcto
- Verificar que todos los archivos estén presentes

## Resultados Esperados

### **Después del Testing Exitoso:**

1. **Casos Asignados**: Los 3 casos del `cases.json` deberían estar asignados
2. **Abogados con Carga**: Los abogados activos deberían tener casos asignados
3. **Balance de Carga**: La carga debería distribuirse entre los abogados disponibles

### **Ejemplo de Salida**:
```
============================================================
RESULTADOS DEL PROCESO DE ASIGNACIÓN
============================================================

1. ESTADO ACTUAL DE LOS CASOS:
+-------+--------------+
| id    | estado_actual|
+-------+--------------+
| CASO1 | ASIGNADO     |
| CASO2 | ASIGNADO     |
| CASO3 | ASIGNADO     |
+-------+--------------+

2. CASOS CON ASIGNACIÓN DE ABOGADOS:
+-------+--------------+------------+------------------+
| id    | estado_actual| abogado_id | abogado_nombre   |
+-------+--------------+------------+------------------+
| CASO1 | ASIGNADO     | A004       | Pedro Suarez     |
| CASO2 | ASIGNADO     | A002       | Juan Pérez       |
| CASO3 | ASIGNADO     | A001       | María González   |
+-------+--------------+------------+------------------+
```

## Próximos Pasos

1. **Personalizar datos de prueba** en `insert_data_agents.py` y `insert_data_cases.py`
2. **Modificar casos** en `cases.json` para probar diferentes escenarios
3. **Ajustar configuración** en `config.py` según necesidades
4. **Implementar tests unitarios** para funciones específicas

## Soporte

Si encuentras problemas:
1. Verificar que todos los prerrequisitos estén instalados
2. Revisar los logs de error en la consola
3. Verificar la configuración de PostgreSQL
4. Asegurar que el archivo `.env` esté configurado correctamente 