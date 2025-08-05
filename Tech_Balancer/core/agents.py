# agents.py

import sys
from datetime import datetime
from pathlib import Path
from core.db import get_db_cursor

# Agregar el directorio raíz del proyecto al path para poder importar Utils
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from Utils.logger_config import setup_logger

logger = setup_logger("abogados")

def get_active_lawyers():
    try:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT id, nombre, email, estado, carga_actual_minutos, casos_asignados_hoy, ultima_asignacion
                FROM abogados
                WHERE estado = %s
            """, ("activo",))
            cols = [desc[0] for desc in cur.description]
            results = [dict(zip(cols, row)) for row in cur.fetchall()]
        logger.info(f"[get_active_lawyers] Se encontraron {len(results)} abogados activos.")
        return results
    except Exception as e:
        logger.error(f"[get_active_lawyers] Error al consultar abogados activos: {e}")
        return []

def select_least_loaded_lawyer(lawyers=None):
    try:
        if lawyers is None:
            lawyers = get_active_lawyers()
        if not lawyers:
            logger.warning("[select_least_loaded_lawyer] No hay abogados activos")
            return None

        def sort_key(lawyer):
            # 1. Fewest assigned cases today
            cases_today = lawyer["casos_asignados_hoy"] if lawyer["casos_asignados_hoy"] is not None else 0
            # 2. Oldest last assignment
            last_assignment = lawyer["ultima_asignacion"] if lawyer["ultima_asignacion"] is not None else datetime.min
            # 3. Least current workload
            current_load = lawyer["carga_actual_minutos"] if lawyer["carga_actual_minutos"] is not None else 0
            return (cases_today, last_assignment, current_load)

        selected = min(lawyers, key=sort_key)
        logger.info(f"[select_least_loaded_lawyer] Seleccionado abogado: {selected['nombre']} (ID: {selected['id']}) - Casos hoy: {selected['casos_asignados_hoy']}, Última asignación: {selected['ultima_asignacion']}, Carga: {selected['carga_actual_minutos']}")
        return selected

    except Exception as e:
        logger.error(f"[select_least_loaded_lawyer] Error al seleccionar abogado: {e}")
        return None

def update_lawyer_load(lawyer_id, new_minutes=30):
    try:
        with get_db_cursor() as cur:
            cur.execute("""
                SELECT carga_actual_minutos, casos_asignados_hoy
                FROM abogados
                WHERE id = %s
            """, (lawyer_id,))
            row = cur.fetchone()
            if not row:
                logger.warning(f"[update_lawyer_load] Abogado {lawyer_id} no encontrado.")
                return
            current_load, cases_today = row
            current_load = current_load or 0
            cases_today = cases_today or 0
            now = datetime.now()
            cur.execute("""
                UPDATE abogados
                SET carga_actual_minutos = %s,
                    casos_asignados_hoy = %s,
                    ultima_asignacion = %s,
                    updated_at = %s
                WHERE id = %s
            """, (current_load + new_minutes, cases_today + 1, now, now, lawyer_id))
        logger.info(f"[update_lawyer_load] Abogado {lawyer_id} actualizado correctamente.")
    except Exception as e:
        logger.error(f"[update_lawyer_load] Error al actualizar abogado: {e}")

def assign_case_to_lawyer(case_id, lawyer_id):
    try:
        now = datetime.now()
        with get_db_cursor() as cur:
            cur.execute("""
                UPDATE casos
                SET estado_actual = %s,
                    timestamp_asignacion = %s,
                    abogado_id = %s,
                    updated_at = %s
                WHERE id = %s
            """, ("ENCOLADO_HUMANO", now, lawyer_id, now, case_id))
        logger.info(f"[assign_case_to_lawyer] Caso {case_id} asignado al abogado {lawyer_id} correctamente.")
    except Exception as e:
        logger.error(f"[assign_case_to_lawyer] Error al asignar el caso {case_id}: {e}")

def assign_cases_to_lawyers(case_list):
    assignments = []
    for case in case_list:
        try:
            lawyer = select_least_loaded_lawyer()
            if not lawyer:
                logger.warning(f"[assign_cases_to_lawyers] No hay abogado disponible para el caso {case.get('id')}")
                assignments.append({"case_id": case.get("id"), "lawyer_id": None})
                continue
            update_lawyer_load(lawyer["id"])
            assign_case_to_lawyer(case.get("id"), lawyer["id"])   # <-- Aquí actualizas el caso en la BD
            assignments.append({"case_id": case.get("id"), "lawyer_id": lawyer["id"]})
            logger.info(f"[assign_cases_to_lawyers] Caso {case.get('id')} asignado al abogado {lawyer['nombre']} (ID: {lawyer['id']})")
        except Exception as e:
            logger.error(f"[assign_cases_to_lawyers] Error al asignar caso {case.get('id')}: {e}")
            assignments.append({"case_id": case.get("id"), "lawyer_id": None})
    return assignments
