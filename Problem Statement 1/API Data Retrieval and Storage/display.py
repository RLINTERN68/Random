from database import fetch_all_books

def display_books():
    books=fetch_all_books()
    print("\n Stored Books")
    print("="*40)

    books=fetch_all_books()

    for book in books:
        print(f"Title:{book[0]}")
        print(f"Author:{book[1]}")
        print(f"Year:{book[2]}")
        print("-"*40)