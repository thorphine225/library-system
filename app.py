from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask & GitHub!"
@app.route("/about")
def about():
    return "Library System - Flask App"

    @app.route("/books")
def books():
    return {"books": ["Python Basics", "Flask Web Dev"]}
    @app.route("/books/<int:book_id>")
def get_book(book_id):
    books_list = ["Python Basics", "Flask Web Dev"]
    if 0 <= book_id < len(books_list):
        return {"id": book_id, "title": books_list[book_id]}
    return {"error": "Book not found"}, 404
if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5050, debug=True)
