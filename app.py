from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        price = float(request.form["price"])
        cost = float(request.form["cost"])
        sales = int(request.form["sales"])

        profit = (price - cost) * sales

        result = f"Your profit is ${profit:.2f}"

    return f"""
    <h1>💰 Profit Calculator</h1>

    <form method="POST">
        Selling price: <input name="price" type="number" step="0.01"><br><br>
        Cost: <input name="cost" type="number" step="0.01"><br><br>
        Number of sales: <input name="sales" type="number"><br><br>

        <button type="submit">Calculate Profit</button>
    </form>

    <h2>{result}</h2>
    """

app.run()
