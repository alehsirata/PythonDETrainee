CREATE_ROOMS_TABLE = """
CREATE TABLE IF NOT EXISTS rooms (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);
"""

CREATE_STUDENTS_TABLE = """
CREATE TABLE IF NOT EXISTS students (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    sex CHAR(1) NOT NULL,
    birthday TIMESTAMP NOT NULL,
    room INT,
    FOREIGN KEY (room) REFERENCES rooms(id) ON DELETE SET NULL
);
"""

CREATE_INDEX_ROOM = """
CREATE INDEX IF NOT EXISTS idx_students_room ON students(room);
"""

INSERT_ROOM = """
INSERT INTO rooms (id, name) VALUES (%s, %s) ON CONFLICT (id) DO NOTHING;
"""

INSERT_STUDENT = """
INSERT INTO students (birthday, id, name, room, sex) VALUES (%s, %s, %s, %s, %s) ON CONFLICT (id) DO NOTHING;
"""

QUERY_STUDENTS_COUNT = """
SELECT rooms.id, rooms.name, COUNT(students.id) as student_count
FROM rooms
LEFT JOIN students ON rooms.id = students.room
GROUP BY rooms.id, rooms.name;
"""

QUERY_MIN_AVG_AGE = """
SELECT rooms.id, rooms.name, AVG(CURRENT_DATE - students.birthday::date) as avg_age
FROM rooms
JOIN students ON rooms.id = students.room
GROUP BY rooms.id, rooms.name
ORDER BY avg_age ASC
LIMIT 5;
"""

QUERY_MAX_AGE_DIFF = """
SELECT rooms.id, rooms.name, MAX(students.birthday::date) - MIN(students.birthday::date) as age_diff
FROM rooms
JOIN students ON rooms.id = students.room
GROUP BY rooms.id, rooms.name
ORDER BY age_diff DESC
LIMIT 5;
"""

QUERY_MIXED_SEX_ROOMS = """
SELECT rooms.id, rooms.name
FROM rooms
JOIN students ON rooms.id = students.room
GROUP BY rooms.id, rooms.name
HAVING COUNT(DISTINCT students.sex) > 1;
"""