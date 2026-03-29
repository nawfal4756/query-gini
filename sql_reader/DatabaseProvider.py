from enum import Enum


class DatabaseProvider(Enum):
    SQL_SERVER = 1
    ORACLE = 2
    MYSQL = 3
    POSTGRESQL = 4
    SQLITE = 5