class Borrower:
    def __init__(self, name: str, contact: str, member_id: str):
        self.name = name
        self.contact = contact
        self.member_id = member_id
    # store (isbn, due_date_str) pairs for simplicity
        self.borrowed = []
    def borrow(self, isbn: str, due_date_str: str):
        self.borrowed.append((isbn, due_date_str))
    def return_book(self, isbn: str):
        for i, (book_isbn, _) in enumerate(self.borrowed):
            if book_isbn == isbn:
                self.borrowed.pop(i)
                return True
        return False
    def __repr__(self):
        return (f"Borrower(name={self.name!r}, contact={self.contact!r}, member_id={self.member_id!r}, "
        f"borrowed={self.borrowed})")