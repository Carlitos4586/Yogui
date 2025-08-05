# main.py

import json
import sys
from pathlib import Path
from core.agents import (
    select_least_loaded_lawyer,
    update_lawyer_load,
    assign_case_to_lawyer,
    logger
)

# Agregar el directorio raíz del proyecto al path para poder importar Utils
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from Utils.logger_config import setup_logger

logger = setup_logger("main")


def load_cases_from_json(json_file):
    with open(json_file, "r", encoding="utf-8") as f:
        return json.load(f)

def process_cases(case_id_list):
    assignments = []
    for case in case_id_list:
        case_id = case.get("id")
        if not case_id:
            logger.warning(f"[main] El caso no tiene un id válido: {case}")
            assignments.append({"case_id": None, "lawyer_id": None, "status": "sin_id"})
            continue
        try:
            lawyer = select_least_loaded_lawyer()
            if not lawyer:
                logger.warning(f"[main] No hay abogado disponible para el caso {case_id}")
                assignments.append({"case_id": case_id, "lawyer_id": None, "status": "no_asignado"})
                continue
            update_lawyer_load(lawyer["id"])
            assign_case_to_lawyer(case_id, lawyer["id"])
            logger.info(f"[main] Caso {case_id} asignado al abogado {lawyer['nombre']} (ID: {lawyer['id']})")
            assignments.append({"case_id": case_id, "lawyer_id": lawyer["id"], "status": "asignado"})
        except Exception as e:
            logger.error(f"[main] Error al procesar el caso {case_id}: {e}")
            assignments.append({"case_id": case_id, "lawyer_id": None, "status": "error"})
    return assignments

if __name__ == "__main__":
    # 1. Cargar los casos a procesar desde el JSON
    cases_to_process = load_cases_from_json("cases.json")  # El archivo está en el mismo directorio

    # 2. Procesar y asignar los abogados a cada caso
    result = process_cases(cases_to_process)

    # 3. Mostrar el resultado en consola
    print("Resultados de asignación:")
    for item in result:
        print(item)