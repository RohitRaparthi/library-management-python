from datetime import datetime, timedelta
from typing import List, Optional
from .book import Book
from .borrower import Borrower

class Library:

    def __init__(self):
        self.books = {} # isbn -> Book
        self.borrowers = {} # member_id -> Borrower


    # Book management
    def add_book(self, title: str, author: str, isbn: str, genre: str, quantity: int):
        if isbn in self.books:
        # increment quantity
            self.books[isbn].quantity += int(quantity)
        else:
            self.books[isbn] = Book(title, author, isbn, genre, int(quantity))


    def update_book(self, isbn: str, title: Optional[str] = None, author: Optional[str] = None, genre: Optional[str] = None, quantity: Optional[int] = None):
        if isbn not in self.books:
            raise KeyError(f"Book with ISBN {isbn} not found")
        b = self.books[isbn]
        if title:
            b.title = title
        if author:
            b.author = author
        if genre:
            b.genre = genre
        if quantity is not None:
            b.change_quantity(int(quantity))


    def remove_book(self, isbn: str):
        if isbn not in self.books:
            raise KeyError(f"Book with ISBN {isbn} not found")
        # simple check: ensure no borrower currently has it
        for borrower in self.borrowers.values():
            for borrowed_isbn, _ in borrower.borrowed:
                if borrowed_isbn == isbn:
                    raise Exception("Cannot remove book: it is currently borrowed")
        del self.books[isbn]

    # Borrower management
    def add_borrower(self, name: str, contact: str, member_id: str):
        if member_id in self.borrowers:
            raise KeyError("Member ID already exists")
        self.borrowers[member_id] = Borrower(name, contact, member_id)

    def update_borrower(self, member_id: str, name: Optional[str] = None, contact: Optional[str] = None):
        if member_id not in self.borrowers:
            raise KeyError("Borrower not found")
        br = self.borrowers[member_id]
        if name:
            br.name = name
        if contact:
            br.contact = contact


    def remove_borrower(self, member_id: str):
        if member_id not in self.borrowers:
            raise KeyError("Borrower not found")
        if self.borrowers[member_id].borrowed:
            raise Exception("Cannot remove borrower with borrowed books")
        del self.borrowers[member_id]


    # Borrowing and returning
    def borrow_book(self, member_id: str, isbn: str, days: int = 14) -> str:
        if member_id not in self.borrowers:
            raise KeyError("Borrower not found")
        if isbn not in self.books:
            raise KeyError("Book not found")
        book = self.books[isbn]
        if book.quantity <= 0:
            raise Exception("No copies available")
        due_date = datetime.now() + timedelta(days=days)
        due_str = due_date.strftime('%Y-%m-%d')
        # reduce quantity and record in borrower
        book.quantity -= 1
        self.borrowers[member_id].borrow(isbn, due_str)
        return due_str


    def return_book(self, member_id: str, isbn: str) -> bool:
        if member_id not in self.borrowers:
            raise KeyError("Borrower not found")
        if isbn not in self.books:
        # allow returning unknown ISBN by accepting and ignoring
            raise KeyError("Book not found in library")
        br = self.borrowers[member_id]
        ok = br.return_book(isbn)
        if not ok:
            raise Exception("This borrower did not borrow that book")
        self.books[isbn].quantity += 1
        return True

    # Search
    def search_by_title(self, query: str) -> List[Book]:
        q = query.lower()
        return [b for b in self.books.values() if q in b.title.lower()]

    def search_by_author(self, query: str) -> List[Book]:
        q = query.lower()
        return [b for b in self.books.values() if q in b.author.lower()]

    def search_by_genre(self, query: str) -> List[Book]:
        q = query.lower()
        return [b for b in self.books.values() if q in b.genre.lower()]

    def availability(self, isbn: str) -> int:
        if isbn not in self.books:
            raise KeyError("Book not found")
        return self.books[isbn].quantity