from database import create_table, insert_book
from api_client import fetch_books_from_api
from display import display_books

def main():
    print("Creating Database....")
    create_table()

    print("Fetching books from API....")
    books=fetch_books_from_api()

    print("Inserting book in the Database....")
    for book in books:
        insert_book(book)
    
    print("Displaying stored books....")
    display_books()

if __name__ == "__main__":
    main()



   
