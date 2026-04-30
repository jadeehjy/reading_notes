class Book:
    def __init__(self, id: int, title: str, author: str):
        self.id = id
        self.title = title
        self.author = author

    def __repr__(self) -> str:
        return f"<Book {self.title}>"

class ReadingNote:
    def __init__(self, id: int, book_id: int, chapter: str, key_points: str, date_recorded: str):
        self.id = id
        self.book_id = book_id
        self.chapter = chapter
        self.key_points = key_points
        self.date_recorded = date_recorded

    def __repr__(self) -> str:
        return f"<ReadingNote for book_id {self.book_id}>"