from sql_reader.DatabaseProvider import DatabaseProvider
from langchain.tools import tool
from sql_reader.SqlServerReader import SqlServerReader


class SqlProcessor:
    def __init__(self, server: str, port: int, username: str, password: str, provider: DatabaseProvider, database: str = None):
        self.server = server
        self.port = port
        self.database = database
        self.username = username
        self.password = password
        self.connection = self.create_connection(provider)
        self.read_schema = tool(self._read_schema)

    def test_connection(self):
        pass

    def _read_schema(self):
        """Reads the database schema and returns a list of tables and their columns."""
        return self.connection.read_schema()

    def execute_query(self):
        pass

    def create_connection(self, database_type):
        match database_type:
            case DatabaseProvider.SQL_SERVER:
                return SqlServerReader(self.server, self.port, self.username, self.password, self.database)
            case _:
                raise NotImplementedError(f"Database type {database_type} is not supported yet.")

    def get_all_databases(self):
        pass