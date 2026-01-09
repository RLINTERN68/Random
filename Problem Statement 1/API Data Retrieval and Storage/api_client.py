import requests
from models import Book
from config import API_URL

def fetch_books_from_api():
    response = requests.get(API_URL)

    if response.status_code != 200:
        raise Exception("API call failed")

    books_data = response.json()
    books = []

    for item in books_data:
        books.append(Book.from_json(item))

    return books
