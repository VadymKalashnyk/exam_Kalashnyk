from flask import Flask, request, jsonify

app = Flask(__name__)

TAX_RATES = {
    "food": 0.07,       
    "standard": 0.20,   
    "luxury": 0.30,     
}


def calculate_tax(amount: float, category: str) -> float:
    """Обчислює суму податку. Генерує ValueError, якщо сума < 0 або невідома група."""
    if amount < 0:
        raise ValueError("Сума покупки не може бути меншою за 0")
    if category not in TAX_RATES:
        raise ValueError(f"Невідома група товарів: {category}")
    return round(amount * TAX_RATES[category], 2)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "service": "Tax Calculator API",
        "categories": TAX_RATES,
        "usage": "GET /tax?amount=1000&category=standard або POST /tax з JSON"
    })


@app.route("/tax", methods=["GET", "POST"])
def tax_endpoint():
    try:
        if request.method == "POST":
            data = request.get_json(silent=True) or request.form
            amount = float(data.get("amount"))
            category = data.get("category", "standard")
        else:
            amount = float(request.args.get("amount"))
            category = request.args.get("category", "standard")

        tax = calculate_tax(amount, category)
        return jsonify({
            "amo***unt": amount,
            "category": category,
            "tax": tax,
            "total": round(amount + tax, 2)
        })
    except (TypeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)