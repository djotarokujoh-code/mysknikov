from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)

DB_PATH = os.environ.get("DB_PATH", "products.db")

@app.route('/search')
def search_products():
    search_term = request.args.get('q', '').strip()

    if len(search_term) > 100:
        return jsonify({"error": "Query too long"}), 400

    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, name, price FROM products WHERE name LIKE ?",
                ("%" + search_term.replace("%", "").replace("_", "") + "%",)
            )
            results = cursor.fetchall()

        data = [
            {"id": row[0], "name": row[1], "price": row[2]}
            for row in results
        ]

        return jsonify(data), 200
    except sqlite3.Error:
        return jsonify({"error": "Database error"}), 500

def calculate_price(items):
    total = 0
    discount = 0.1

    for item in items:
        price = item.get("price", 0)

        if price > 100:
            total += price * (1 - discount)
        else:
            total += price
    return total

@app.route('/config')
def show_config():
    return jsonify({"message": "Access denied"}), 403

if __name__ == '__main__':
    app.run(debug=False)
