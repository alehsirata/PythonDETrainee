import os
import argparse
from dotenv import load_dotenv
import queries
from dbconnect import DatabaseConnection
from load_data import DataLoader, JSONReader
from data_export import JsonExporter, XmlExporter

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--students", required=True)
    parser.add_argument("--rooms", required=True)
    parser.add_argument("--format", choices=["json", "xml"], required=True)
    args = parser.parse_args()

    load_dotenv()

    with DatabaseConnection(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    ) as db:

        db.execute_query(queries.CREATE_ROOMS_TABLE)
        db.execute_query(queries.CREATE_STUDENTS_TABLE)
        db.execute_query(queries.CREATE_INDEX_ROOM)

        reader = JSONReader()
        loader = DataLoader(db, reader)
        loader.load_rooms(args.rooms)
        loader.load_students(args.students)

        data_export = {
            "students_count": db.fetch_all(queries.QUERY_STUDENTS_COUNT),
            "min_avg_age": db.fetch_all(queries.QUERY_MIN_AVG_AGE),
            "max_age_diff": db.fetch_all(queries.QUERY_MAX_AGE_DIFF),
            "mixed_sex_rooms": db.fetch_all(queries.QUERY_MIXED_SEX_ROOMS)
        }

    if args.format == "json":
        exporter = JsonExporter()
        filename = "report.json"
    else:
        exporter = XmlExporter()
        filename = "report.xml"

    exporter.export(data_export, filename)

if __name__ == "__main__":
    main()