# 📚 Library Management System (Python OOP)

A **console-based library management system** built using **Python Object-Oriented Programming (OOP)** concepts.  
This project manages books, borrowers, and borrowing/returning operations entirely in-memory (no database).

---

## 🚀 Features

### 📘 Book Management
- Add new books with details (title, author, ISBN, genre, quantity)
- Update book information
- Remove books from the library
- View all available books

### 👤 Borrower Management
- Add new borrowers (name, contact, membership ID)
- Update borrower contact details
- Remove borrowers from the system

### 🔄 Borrowing & Returning
- Borrow books (links borrower to book with 14-day due date)
- Return borrowed books
- Automatically update book quantity
- Check overdue books

### 🔍 Search
- Search books by title, author, or genre

---

## 🏗️ Tech Stack

| Component | Description |
|------------|-------------|
| **Language** | Python 3.8+ |
| **Libraries** | `datetime` (standard library) |
| **Storage** | In-memory lists (no database) |
| **Interface** | Command-line interface (CLI) |

---

## 📂 Project Structure

```plaintext
library-management-python/
├── src/
│   ├── book.py          # Book class definition
│   ├── borrower.py      # Borrower class definition
│   └── library.py       # Library management logic
├── main.py              # Entry point (menu-driven console app)
└── README.md            # Project documentation
```

---

## ▶️ How to Run

### 🧩 1. Clone the Repository
```bash
git clone https://github.com/Maheeth1/library-management-python.git
cd library-management-python
```

### ⚙️ 2. Run the Application
```bash
python main.py
```

### 🧠 3. Example Run
```plaintext
========== LIBRARY MANAGEMENT ==========
1. Add Book
2. List Books
3. Add Borrower
4. Borrow Book
5. Return Book
6. Search Books
7. Check Overdue Books
8. Exit
Enter your choice: 1
Enter title: The Alchemist
Enter author: Paulo Coelho
Enter ISBN: 12345
Enter genre: Fiction
Enter quantity: 5
Book added successfully.
```

---

## 🧩 OOP Concepts Used

| Concept | Implementation |
|----------|----------------|
| **Encapsulation** | Each class manages its own data and exposes controlled methods |
| **Abstraction** | Simplified operations like `borrow_book()` and `return_book()` hide complexity |
| **Composition** | `Library` class contains `Book` and `Borrower` objects |
| **Polymorphism** | `__str__()` methods for readable object representation |

---

## 🧠 Example Workflow

1. Add books and borrowers  
2. Borrow a book (system sets a due date 14 days ahead)  
3. Return the book (quantity restored)  
4. Search for books or check overdue ones anytime  

---

## 🧾 .gitignore (Recommended)

Create a `.gitignore` file in your project root with the following content:

```plaintext
__pycache__/
*.pyc
*.pyo
*.pyd
.env
.vscode/
.idea/
.DS_Store
```

---

## ⚙️ GitHub Setup Commands

Run the following commands to initialize and push your project to GitHub:

```bash
git init
git add .
git commit -m "Initial commit - Library Management System"
git branch -M main
git remote add origin https://github.com/Maheeth1/library-management-python.git
git push -u origin main
```

---

## 🏁 Future Enhancements

- Persistent storage using SQLite or JSON  
- Fine/penalty calculation for overdue books  
- GUI using Tkinter or web app using Flask/Django  
- Unit testing with `pytest`

---

## 👨‍💻 Author

**Maheeth T**  
Simplified backend assignment for **VENHAN** using Python OOP principles.

---

## 📜 License

This project is open-source under the **MIT License**.  
You are free to modify and use it for educational or personal purposes.
