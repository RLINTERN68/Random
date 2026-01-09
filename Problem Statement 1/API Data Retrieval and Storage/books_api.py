from fastapi import FastAPI
app=FastAPI(title="book")
@app.get("/books")
def get_books():
    return[
        {
            "title":"Clean Code",
            "author":"Robert C. Martin",
            "publication_year":2008,
        },
        {
            "title":"The Pragmatic Programmer",
            "author":"Andrew Hunt",
            "publication_year":1999
        },
        {
            "title":"Design Patterns",
            "author":"Gang of Four",
            "publication_year":1984
        }
    ]