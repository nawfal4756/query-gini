from sql_reader.ISqlReader import ISqlReader
import mssql_python

class SqlServerReader(ISqlReader):
    def __init__(self, server, port, username, password, database = None):
        super().__init__(server, port, username, password, database)
        self.connection = self.create_connection()
        self.cursor = self.connection.cursor()

    def execute_query(self):
        pass

    def test_connection(self):
        pass

    def read_schema(self):
        self.cursor.execute("SELECT TABLE_NAME, COLUMN_NAME, COLUMN_DEFAULT, IS_NULLABLE, DATA_TYPE FROM INFORMATION_SCHEMA.COLUMNS")
        headers = tuple(col[0] for col in self.cursor.description)
        result = self.cursor.fetchall()

        return [headers] + result

    def create_connection(self):
        conn_str = (
            rf'SERVER={self.server},{self.port};'
            rf'DATABASE={self.database if self.database else "master" };'
            rf'UID={self.username};'
            rf'PWD={self.password};'
            r'TrustServerCertificate=yes;'
        )
        return mssql_python.connect(conn_str)

    def get_all_databases(self):
        self.cursor.execute("SELECT name FROM sys.databases")
        databases = [row[0] for row in self.cursor.fetchall()]
        return databases

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.cursor.close()
        self.connection.close()