import json
from queries import INSERT_ROOM, INSERT_STUDENT

class DataLoader:
    def __init__(self, db_connection):
        self.db = db_connection

    def load_rooms(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as file:
            rooms_data = json.load(file)

        for room in rooms_data:
            self.db.execute_query(INSERT_ROOM, (room['id'], room['name']))

    def load_students(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as file:
            students_data = json.load(file)

        for student in students_data:
            self.db.execute_query(INSERT_STUDENT, (
                student['birthday'],
                student['id'],
                student['name'],
                student['room'],
                student['sex']
            ))

