from Persistence_Module.db_factory import CRUDFactory
from Persistence_Module.db_config import DBConfig
import sys
from typing import Dict
from Utils.logger_config import setup_logger
import os
from dotenv import load_dotenv

load_dotenv()

logger = setup_logger("tests")

print(os.getenv("DB_PORT"))

# Configuración de conexión a Postgres
config = DBConfig(
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

TABLE_NAME = os.getenv("TABLE_NAME")

def test_connection() -> bool:
    """
    Prueba la conexión a la base de datos
    """
    logger.info("[test_connection]---Probando conexión...")
    try:
        # Instanciar crud factory para probar la conexión
        CRUDFactory.get_crud(TABLE_NAME, config)
        return True
    except Exception as e:
        logger.error(f"[test_connection]---Error en conexión a la base de datos: {e}")
        return False


def test_insert() -> bool:
    """
    Prueba la inserción de datos en la tabla
    """
    logger.info("[test_insert]---Probando inserción...")
    try:
        crud = CRUDFactory.get_crud(TABLE_NAME, config)
        data = {
            "id": "A004",
            "nombre": "Lucía Herrera",
            "email": "lucia.herrera@ejemplo.com",
            "estado": "activo",
            "carga_actual_minutos": 0,
            "casos_asignados_hoy": 5,
            "ultima_asignacion":"2025-08-04 02:34:31"
        }
        inserted = crud.insert(data)
        logger.info(f"Insertado: {inserted}")
        return inserted is not None
    except Exception as e:
        logger.error(f"[test_insert]---Error en test_insert: {e}")
        return False


def test_update() -> bool:
    """
    Prueba la actualización de un registro
    """
    logger.info("[test_update]---Probando actualización...")
    try:
        crud = CRUDFactory.get_crud(TABLE_NAME, config)
        update_data = {
            "estado": "inactivo",
            "updated_at": "2024-08-05 00:00:00"
        }
        id = "A004"
        id_column = 'id'
        updated = crud.update(id, update_data,id_column)
        logger.info(f"[test_update]---Actualizado: {updated}")
        return True
    except Exception as e:
        logger.error(f"[test_update]---Error en test_update: {e}")
        return False


def test_get_by_id() -> bool:
    """
    Prueba la consulta por PK 
    """
    logger.info("[test_get_by_id]---Probando búsqueda por identificador...")
    try:
        crud = CRUDFactory.get_crud(TABLE_NAME, config)
        id_value = 'A004'
        id_column= 'id'
        result = crud.get_by_id(id_value, id_column)
        logger.info(f"[test_get_by_id]---Obtenido: {result}")
        return result is not None
    
    except Exception as e:

        logger.error(f"[test_get_by_id]---Error en test_get_by_id: {e}")
        return False


def test_delete() -> bool:
    """
    Prueba la eliminación del registro
    """
    logger.info("[test_delete]---Probando eliminación...")
    try:
        crud = CRUDFactory.get_crud(TABLE_NAME, config)
        id_value = 'A004'
        id_column= 'id'
        deleted = crud.delete(id_value, id_column)
        logger.info(f"[test_delete]---: {deleted}")
        return deleted is not None
    except Exception as e:
        logger.error(f"[test_delete]---Error en test_delete: {e}")
        return False


def run_all_tests() -> Dict[str, bool]:
    """
    Ejecuta todas las pruebas del sistema.
    """
    logger.info("############### INICIANDO PRUEBAS ###############")

    results = {
        "Conexión a BD": test_connection(),
        "Insertar registro": test_insert(),
        "Actualizar registro": test_update(),
        "Obtener por ID": test_get_by_id(),
        "Eliminar registro": test_delete(),
    }

    return results


def print_summary(results: Dict[str, bool]) -> bool:
    """
    Imprime un resumen de los resultados de las pruebas.
    """
    logger.info(f"\n{'='*60}")
    logger.info("############### RESUMEN DE PRUEBAS ###############")
    logger.info(f"{'='*60}")

    passed = sum(1 for result in results.values() if result)
    total = len(results)

    for test_name, result in results.items():
        status = "✅ PASÓ" if result else "❌ FALLÓ"
        logger.info(f"{status} {test_name}")

    logger.info(f"\n ############### Resultado: {passed}/{total} pruebas pasaron")

    if passed == total:
        logger.info("############### ¡Todas las pruebas pasaron! El sistema está funcionando correctamente.")
        return True
    else:
        logger.error(f"############### {total - passed} pruebas fallaron. Revisa la configuración.")
        return False


def main():
    """
    Función principal del script de pruebas.
    """
    logger.info("############### SISTEMA DE PRUEBAS - MODULO PERSISTENCIA")
    logger.info("=" * 50)

    try:
        results = run_all_tests()
        all_passed = print_summary(results)
        sys.exit(0 if all_passed else 1)

    except KeyboardInterrupt:
        logger.info("############### Pruebas interrumpidas por el usuario")
        sys.exit(1)
    except Exception as e:
        logger.exception(f"############### Error inesperado durante las pruebas: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
