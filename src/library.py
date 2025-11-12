from datetime import datetime, timedelta
from src.book import Book
from src.borrower import Borrower

class Library:
    def __init__(self):
        self.books = []
        self.borrowers = []

    # ----------------- Book Management -----------------
    def add_book(self, book):
        for b in self.books:
            if b.isbn == book.isbn:
                print("Book already exists. Updating quantity.")
                b.update_book_info(quantity=b.quantity + book.quantity)
                return
        self.books.append(book)
        print("Book added successfully.")

    def update_book(self, isbn, **kwargs):
        for book in self.books:
            if book.isbn == isbn:
                book.update_book_info(**kwargs)
                print("Book details updated.")
                return
        print("Book not found.")

    def remove_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                self.books.remove(book)
                print("Book removed from library.")
                return
        print("Book not found.")

    def list_books(self):
        if not self.books:
            print("No books in the library.")
        for book in self.books:
            print(book)

    # ----------------- Borrower Management -----------------
    def add_borrower(self, borrower):
        for b in self.borrowers:
            if b.membership_id == borrower.membership_id:
                print("Borrower already exists.")
                return
        self.borrowers.append(borrower)
        print("Borrower added successfully.")

    def update_borrower(self, membership_id, new_contact):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                borrower.update_contact(new_contact)
                print("Borrower contact updated.")
                return
        print("Borrower not found.")

    def remove_borrower(self, membership_id):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                self.borrowers.remove(borrower)
                print("Borrower removed successfully.")
                return
        print("Borrower not found.")

    # ----------------- Borrowing System -----------------
    def borrow_book(self, membership_id, isbn):
        borrower = next((b for b in self.borrowers if b.membership_id == membership_id), None)
        book = next((bk for bk in self.books if bk.isbn == isbn), None)

        if not borrower:
            print("Borrower not found.")
            return
        if not book:
            print("Book not found.")
            return
        if not book.is_available():
            print("Book is currently unavailable.")
            return

        book.quantity -= 1
        due_date = datetime.now() + timedelta(days=14)
        borrower.borrowed_books.append((book, due_date))
        print(f"Book borrowed successfully. Due date: {due_date.strftime('%Y-%m-%d')}")

    def return_book(self, membership_id, isbn):
        borrower = next((b for b in self.borrowers if b.membership_id == membership_id), None)
        if not borrower:
            print("Borrower not found.")
            return

        for borrowed_book, due_date in borrower.borrowed_books:
            if borrowed_book.isbn == isbn:
                borrowed_book.quantity += 1
                borrower.borrowed_books.remove((borrowed_book, due_date))
                print("Book returned successfully.")
                return
        print("Book not found in borrower’s record.")

    def check_overdue_books(self):
        today = datetime.now()
        print("Overdue Books:")
        for borrower in self.borrowers:
            for book, due_date in borrower.borrowed_books:
                if today > due_date:
                    days_overdue = (today - due_date).days
                    print(f"{book.title} - Borrower: {borrower.name}, Overdue by {days_overdue} days.")

    def search_books(self, keyword):
        print(f"Search results for '{keyword}':")
        results = [book for book in self.books if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower() or keyword.lower() in book.genre.lower()]
        if not results:
            print("No matching books found.")
        for book in results:
            print(book)
