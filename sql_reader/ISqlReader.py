from abc import ABC, abstractmethod


class ISqlReader(ABC):
    def __init__(self, server, port, username, password, database = None):
        """

        :type server: str
        :type port: int
        """
        self.server = server
        self.port = port
        self.database = database
        self.username = username
        self.password = password

    @abstractmethod
    def test_connection(self):
        pass

    @abstractmethod
    def read_schema(self):
        pass

    @abstractmethod
    def execute_query(self):
        pass

    @abstractmethod
    def create_connection(self):
        pass

    @abstractmethod
    def get_all_databases(self):
        pass