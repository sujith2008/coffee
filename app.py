
from flask import Flask, render_template, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)

DATABASE = Path(__file__).with_name("coffee.db")

# Coffee items
COFFEES = [
    ("Ethiopian Yirgacheffe", "Bright, floral and fruity coffee."),
    ("Sumatra Mandheling", "Rich, earthy and full-bodied."),
    ("Brazilian Black Nitro", "Smooth coffee with bold flavour."),
    ("Vanilla Latte", "Espresso with milk and vanilla."),
    ("Mexican Chiapas", "Balanced coffee with mild sweetness."),
    ("Cold Brew", "Smooth and chilled coffee."),
    ("Pavé Café", "Classic cafe-style coffee.")
]

# Database connection
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# Create database and table
def initialize_database():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS coffees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                description TEXT NOT NULL,
                votes INTEGER DEFAULT 0
            )
        """)

        for name, description in COFFEES:
            conn.execute("""
                INSERT OR IGNORE INTO coffees
                (name, description)
                VALUES (?, ?)
            """, (name, description))

# Home page
@app.route("/")
def home():
    with get_db() as conn:
        coffees = conn.execute(
            "SELECT * FROM coffees ORDER BY id"
        ).fetchall()

    return render_template("index.html", coffees=coffees)

# Vote operation
@app.route("/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    with get_db() as conn:
        cursor = conn.execute("""
            UPDATE coffees
            SET votes = votes + 1
            WHERE id = ?
        """, (coffee_id,))

        if cursor.rowcount == 0:
            return jsonify({"error": "Coffee not found"}), 404

        coffee = conn.execute("""
            SELECT id, votes FROM coffees
            WHERE id = ?
        """, (coffee_id,)).fetchone()

    return jsonify({
        "id": coffee["id"],
        "votes": coffee["votes"]
    })

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
