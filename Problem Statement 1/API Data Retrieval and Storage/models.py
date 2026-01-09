class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year

    @staticmethod
    def from_json(data):
        return Book(
            data["title"],
            data["author"],
            data["publication_year"]
        )
