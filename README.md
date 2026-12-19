# Online Library System

A Python desktop application built with **Tkinter** and **SQLite** to manage books, users, and borrow/return transactions. Developed as a BCA Semester VI minor project.

## Features
- **Admin Module (`modules/admin.py`):** Add, update, and remove books; manage user accounts; issue and return books; view reports.
- **User Module (`modules/user.py`):** Search books by title, author, or genre; borrow and return books; view issued books and status.
- **Database Layer (`db.py` / `main.py`):** Initializes and manages SQLite tables (`books`, `users`, `transactions`).

## Project Structure
```text
.
├── main.py
├── db.py
├── requirements.txt
├── .gitignore
├── README.md
├── modules/
│   ├── __init__.py
│   ├── admin.py
│   └── user.py
├── Screenshot1.jpg
├── Screenshot2.jpg
└── Screenshot3.jpg
