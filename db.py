import sqlite3

def get_conn():
    conn = sqlite3.connect("library.db")
    conn.row_factory = sqlite3.Row
    return conn

def setup_database():
    conn = get_conn()
    cur = conn.cursor()

    # Books table
    cur.execute('''
        CREATE TABLE IF NOT EXISTS books (
            BookID INTEGER PRIMARY KEY AUTOINCREMENT,
            Title TEXT,
            Author TEXT,
            Genre TEXT,
            Availability TEXT DEFAULT 'Yes'
        )
    ''')

    # Users table
    cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            UserID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT,
            Contact TEXT,
            Role TEXT
        )
    ''')

    # Transactions table
    cur.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            TransactionID INTEGER PRIMARY KEY AUTOINCREMENT,
            UserID INTEGER,
            BookID INTEGER,
            IssueDate TEXT,
            ReturnDate TEXT,
            Status TEXT
        )
    ''')

    # Default admin
    cur.execute("SELECT * FROM users WHERE Role='Admin'")
    if not cur.fetchone():
        cur.execute("INSERT INTO users (Name, Contact, Role) VALUES (?, ?, ?)", ("admin", "1234", "Admin"))

    conn.commit()
    conn.close()
