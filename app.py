from flask import Flask, request, jsonify, send_from_directory
import json, os

app = Flask(__name__)
DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE) as f:
        return json.load(f)

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f)

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/expenses", methods=["GET"])
def get_expenses():
    return jsonify(load_expenses())

@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.json
    expenses = load_expenses()
    expenses.append({
        "id": len(expenses) + 1,
        "title": data["title"],
        "amount": float(data["amount"]),
        "category": data["category"],
        "date": data["date"]
    })
    save_expenses(expenses)
    return jsonify({"message": "Added!"})

@app.route("/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    expenses = load_expenses()
    expenses = [e for e in expenses if e["id"] != expense_id]
    save_expenses(expenses)
    return jsonify({"message": "Deleted!"})

if __name__ == "__main__":
    app.run(debug=True)