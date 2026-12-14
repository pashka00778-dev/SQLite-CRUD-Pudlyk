import sqlite3

DB_NAME = "data.db"


def create_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_db_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER,
            status TEXT NOT NULL DEFAULT 'unread'
        )
    """)
    conn.commit()
    conn.close()


def insert_book(title, author, year, status="unread"):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, year, status) VALUES (?, ?, ?, ?)",
        (title, author, year, status),
    )
    conn.commit()
    conn.close()


def get_all_books():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books ORDER BY id DESC")
    books = cursor.fetchall()
    conn.close()
    return books


def get_book_by_id(book_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    book = cursor.fetchone()
    conn.close()
    return book


def update_book(book_id, title, author, year, status):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE books
        SET title = ?, author = ?, year = ?, status = ?
        WHERE id = ?
        """,
        (title, author, year, status, book_id),
    )
    conn.commit()
    conn.close()


def update_book_status(book_id, status):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE books SET status = ? WHERE id = ?",
        (status, book_id),
    )
    conn.commit()
    conn.close()


def delete_book(book_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()