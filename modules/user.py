from db import get_conn

def search_book(keyword):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM books WHERE Title LIKE ?", ('%' + keyword + '%',))
    data = cur.fetchall()
    conn.close()
    return data
