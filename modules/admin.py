from db import get_conn
import datetime

def add_book(title, author, genre):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO books (Title, Author, Genre, Availability) VALUES (?, ?, ?, 'Yes')",
                (title, author, genre))
    conn.commit()
    conn.close()

def remove_book(book_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM books WHERE BookID=?", (book_id,))
    conn.commit()
    conn.close()

def issue_book(user_id, book_id):
    conn = get_conn()
    cur = conn.cursor()
    issue_date = datetime.date.today().isoformat()
    cur.execute("UPDATE books SET Availability='No' WHERE BookID=?", (book_id,))
    cur.execute("INSERT INTO transactions (UserID, BookID, IssueDate, Status) VALUES (?, ?, ?, 'Issued')",
                (user_id, book_id, issue_date))
    conn.commit()
    conn.close()

def return_book(transaction_id):
    conn = get_conn()
    cur = conn.cursor()
    return_date = datetime.date.today().isoformat()
    cur.execute("UPDATE transactions SET ReturnDate=?, Status='Returned' WHERE TransactionID=?",
                (return_date, transaction_id))
    cur.execute("UPDATE books SET Availability='Yes' WHERE BookID=(SELECT BookID FROM transactions WHERE TransactionID=?)",
                (transaction_id,))
    conn.commit()
    conn.close()

def view_transactions():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM transactions")
    data = cur.fetchall()
    conn.close()
    return data
