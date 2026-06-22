from flask import Flask, render_template
import sqlite3
import random

app = Flask(__name__)

# Sample quotes
quotes = [
    ("Success is not final, failure is not fatal.", "Winston Churchill"),
    ("Stay hungry, stay foolish.", "Steve Jobs"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("The best way to predict the future is to create it.", "Peter Drucker")
]

# Create database and table
def init_db():
    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT,
            author TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    # Get random quote
    quote, author = random.choice(quotes)

    # Save quote to database
    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO quotes (quote, author) VALUES (?, ?)",
        (quote, author)
    )

    conn.commit()

    # Get quote history
    cur.execute(
        "SELECT quote, author FROM quotes ORDER BY id DESC"
    )

    history = cur.fetchall()

    conn.close()

    return render_template(
        "index.html",
        quote=quote,
        author=author,
        history=history
    )

if __name__ == "__main__":
    app.run(debug=True)