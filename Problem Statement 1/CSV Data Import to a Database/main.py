from database import create_table,fetch_users
from import_csv import import_csv_to_db

def main():
    print("Creating database and table...")
    create_table()
    print("Importing CSV data into database...")
    import_csv_to_db("users.csv")
    print("\nStored Users:")
    print("-"*30)
    users=fetch_users()
    for name,email in users:
        print(f"Name:{name}")
        print(f"Email:{email}")
        print("-"*30)

if __name__ == "__main__":
    main()