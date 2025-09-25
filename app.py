from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret")

books = []
book_id_counter = 1

@app.route("/")
def index():
    return render_template("index.html", books=books)

@app.route("/add", methods=["GET", "POST"])
def add_book():
    global book_id_counter
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        genre = request.form.get("genre", "").strip()
        if not title or not author:
            flash("Title and Author are required.")
            return redirect(url_for("add_book"))
        books.append({"id": book_id_counter, "title": title, "author": author, "genre": genre, "read": False})
        book_id_counter += 1
        flash("Book added successfully!")
        return redirect(url_for("index"))
    return render_template("add_book.html")

@app.route("/toggle/<int:book_id>")
def toggle_read(book_id):
    for book in books:
        if book["id"] == book_id:
            book["read"] = not book["read"]
            break
    flash("Book status updated.")
    return redirect(url_for("index"))

@app.route("/delete/<int:book_id>")
def delete_book(book_id):
    global books
    books = [b for b in books if b["id"] != book_id]
    flash("Book deleted.")
    return redirect(url_for("index"))

if __name__ == '__main__':
    app.run(debug=True)