from dataclasses import dataclass


##desde py3.7 se pueden agregar atributos sin otros cambios
@dataclass
class DBConfig:
    host: str # default    host: str = localhost
    port: int # default    port: int = 5432
    database: str # default    database: str = postgres
    user: str # default    user: str = postgres
    password: str   # default    password: str = 12345
    