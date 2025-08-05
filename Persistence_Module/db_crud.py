from Persistence_Module.db_connection import PostgresConnection
from Persistence_Module.db_config import DBConfig
from psycopg2.extras import Json
from Utils.logger_config import setup_logger

logger = setup_logger("db_crud")


#
class BaseCRUD:
    def __init__(self, table_name: str, config: DBConfig):
        self.table_name = table_name
        self.config = config

    def get_all(self):
        logger.info(f"[Modulo persistencia][db_crud][get_all]--Retornando valores de {self.table_name}")
        with PostgresConnection(self.config) as cursor:
            cursor.execute(f"SELECT * FROM {self.table_name}")
            return cursor.fetchall()

    def get_by_id(self, id_value, id_column="id"):
        logger.info(f"[Modulo persistencia][db_crud][get_by_id]--Retornando valores de {self.table_name} para id {id_column}")
        with PostgresConnection(self.config) as cursor:
            query = f"SELECT * FROM {self.table_name} WHERE {id_column} = %s"
            cursor.execute(query, (id_value,))
            return cursor.fetchone()

    def insert(self, data: dict):
        logger.info(f"[Modulo persistencia][db_crud][insert]--Ingresando valores en tabla{self.table_name}")
        with PostgresConnection(self.config) as cursor:
        # En caso que existan columnas jsonb
            data_serialized = {
                k: Json(v) if isinstance(v, (dict, list)) else v
                for k, v in data.items()
            }

            columns = ', '.join(data_serialized.keys())
            placeholders = ', '.join(['%s'] * len(data_serialized))
            query = f"INSERT INTO {self.table_name} ({columns}) VALUES ({placeholders}) RETURNING *"

            cursor.execute(query, tuple(data_serialized.values()))
            return cursor.fetchone()

    def update(self, id_values, data: dict, id_columns="id"):
        logger.info(f"[Modulo persistencia][db_crud][update]--Actualizando valores en tabla{self.table_name} e id {id_values}")
        if isinstance(id_columns, str):
            id_columns = [id_columns]
        if not isinstance(id_values, list):
            id_values = [id_values]

        if len(id_columns) != len(id_values):
            logger.error(f"Las columnas PK y sus valores deben tener la misma longitud")
            raise ValueError(f"Las columnas PK y sus valores deben tener la misma longitud")

        set_clause = ', '.join([f"{k} = %s" for k in data.keys()])
        where_clause = ' AND '.join([f"{col} = %s" for col in id_columns])
        values = list(data.values()) + list(id_values)

        query = f"UPDATE {self.table_name} SET {set_clause} WHERE {where_clause} RETURNING *"

        with PostgresConnection(self.config) as cursor:
            cursor.execute(query, values)
            return cursor.fetchone()
            
    def delete(self, id_values, id_columns="id"):

        logger.info(f"[Modulo persistencia][db_crud][delete]--Eliminando id valores {id_values} en tabla {self.table_name}")
        
        if isinstance(id_columns, str):
            id_columns = [id_columns]
        if not isinstance(id_values,list):
            id_values = [id_values]

        if len(id_columns) != len(id_values):
            logger.error(f"Las columnas PK y sus valores deben tener la misma longitud")
            raise ValueError(f"Las columnas PK y sus valores deben tener la misma longitud")

        where_clause = ' AND '.join([f"{col} = %s" for col in id_columns])
        query = f"DELETE FROM {self.table_name} WHERE {where_clause} RETURNING *"

        with PostgresConnection(self.config) as cursor:
            cursor.execute(query, id_values)
            return cursor.fetchone()