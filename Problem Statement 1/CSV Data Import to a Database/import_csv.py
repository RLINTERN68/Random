import csv
from database import insert_user

def import_csv_to_db(csv_file):
    with open(csv_file, newline="",encoding="utf-8") as file:
        reader=csv.DictReader(file)

        for row in reader:
            insert_user(row["name"],row["email"])
