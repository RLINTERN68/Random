import sqlite3
DATABASE_NAME="users.db"
def get_connection():
    return sqlite3.connect(DATABASE_NAME)
def create_table():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL
    )
    ''')
    conn.commit()
    conn.close()

def insert_user(name,email):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(
        "INSERT INTO users (name,email) values(?,?)",
        (name,email)
    )
    conn.commit()
    conn.close()
def fetch_users():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("SELECT name,email FROM users")
    rows=cursor.fetchall()
    conn.close()
    return rows