from Persistence_Module.db_crud import BaseCRUD
from Persistence_Module.db_config import DBConfig

class CRUDFactory:

    @staticmethod
    def get_crud(table_name: str, config: DBConfig):
        return BaseCRUD(table_name, config)
    
    ##Se pueden agregar otros métodos de queries adhoc