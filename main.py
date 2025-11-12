from src.book import Book
from src.borrower import Borrower
from src.library import Library

def main():
    library = Library()

    while True:
        print("\n========== LIBRARY MANAGEMENT ==========")
        print("1. Add Book")
        print("2. List Books")
        print("3. Add Borrower")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Search Books")
        print("7. Check Overdue Books")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Enter title: ")
            author = input("Enter author: ")
            isbn = input("Enter ISBN: ")
            genre = input("Enter genre: ")
            quantity = int(input("Enter quantity: "))
            library.add_book(Book(title, author, isbn, genre, quantity))

        elif choice == '2':
            library.list_books()

        elif choice == '3':
            name = input("Enter borrower name: ")
            contact = input("Enter contact: ")
            membership_id = input("Enter membership ID: ")
            library.add_borrower(Borrower(name, contact, membership_id))

        elif choice == '4':
            membership_id = input("Enter membership ID: ")
            isbn = input("Enter book ISBN: ")
            library.borrow_book(membership_id, isbn)

        elif choice == '5':
            membership_id = input("Enter membership ID: ")
            isbn = input("Enter book ISBN: ")
            library.return_book(membership_id, isbn)

        elif choice == '6':
            keyword = input("Enter keyword to search (title/author/genre): ")
            library.search_books(keyword)

        elif choice == '7':
            library.check_overdue_books()

        elif choice == '8':
            print("Exiting Library Management System.")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
