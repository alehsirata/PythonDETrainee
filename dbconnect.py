import psycopg2
from psycopg2.extras import execute_batch
from typing import List, Dict, Tuple, Any, Optional

class DatabaseConnection:
    def __init__(self, dbname: str, user: str, password: str, host: str="localhost", port: str="5432"):
        self.params = {
            "dbname": dbname,
            "user": user,
            "password": password,
            "host": host,
            "port": port
        }
        self.connection = None
        self.cursor = None

    def connect(self):
        self.connection = psycopg2.connect(**self.params)
        self.cursor = self.connection.cursor()

    def execute_query(self, query: str, params: Optional[Tuple[Any, ...]] = None):
        self.cursor.execute(query, params)
        self.connection.commit()

    def execute_batch_query(self, query: str, params: List[Tuple[Any, ...]], batch_size=100):
        execute_batch(self.cursor, query, params, batch_size)
        self.connection.commit()

    def fetch_all(self, query: str, params: Optional[Tuple[Any, ...]] = None) -> List[Dict[str, Any]]:
        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()

    def __enter__(self) -> 'DatabaseConnection':
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None and self.connection:
            self.connection.rollback()
        self.close()