import sqlite3
from config import DATABASE_NAME

def get_connection():
    return sqlite3.connect(DATABASE_NAME)

def create_table():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    publication_year INTEGER
    )
    ''')
    conn.commit()
    conn.close()

def insert_book(book):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute('''
    INSERT INTO books(title, author, publication_year)
    VALUES(?, ?, ?)
    ''', (book.title,book.author,book.publication_year))
    conn.commit()
    conn.close()

def fetch_all_books():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("SELECT title,author,publication_year FROM books")
    rows=cursor.fetchall()
    conn.close()
    return rows