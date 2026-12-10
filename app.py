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
if __name__ == "__main__":
    app.run(debug=True)
