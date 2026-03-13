import json
from queries import INSERT_ROOM, INSERT_STUDENT
from typing import List, Dict, Any

class JSONReader:
    def read(self, file_path: str) -> List[Dict[str, Any]]:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
        return data

class DataLoader:
    def __init__(self, db_connection, file_reader: JSONReader):
        self.db = db_connection
        self.reader = file_reader

    def load_rooms(self, file_path: str) -> None:
        rooms_data = self.reader.read(file_path)
        params = [(room['id'], room['name']) for room in rooms_data]
        self.db.execute_batch_query(INSERT_ROOM, params)

    def load_students(self, file_path: str) -> None:
        students_data = self.reader.read(file_path)
        params = [(
            student['birthday'],
            student['id'],
            student['name'],
            student['room'],
            student['sex']
        ) for student in students_data]
        self.db.execute_batch_query(INSERT_STUDENT, params)

