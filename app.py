from flask import Flask, redirect, render_template, request, url_for
import database_connector as db

app = Flask(__name__)
db.create_db_table()


@app.route("/")
def index():
    books = db.get_all_books()
    return render_template("index.html", books=books)


@app.route("/add", methods=["POST"])
def add_book():
    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()
    year_raw = request.form.get("year", "").strip()
    status = request.form.get("status", "unread").strip() or "unread"

    year = int(year_raw) if year_raw.isdigit() else None

    if title and author:
        db.insert_book(title, author, year, status)

    return redirect(url_for("index"))


@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit_book(book_id):
    book = db.get_book_by_id(book_id)
    if book is None:
        return redirect(url_for("index"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        year_raw = request.form.get("year", "").strip()
        status = request.form.get("status", "unread").strip() or "unread"

        year = int(year_raw) if year_raw.isdigit() else None

        if title and author:
            db.update_book(book_id, title, author, year, status)

        return redirect(url_for("index"))

    return render_template("edit.html", book=book)


@app.route("/status/<int:book_id>/<new_status>")
def change_status(book_id, new_status):
    if new_status in ("unread", "reading", "read"):
        db.update_book_status(book_id, new_status)
    return redirect(url_for("index"))


@app.route("/delete/<int:book_id>")
def remove_book(book_id):
    db.delete_book(book_id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)