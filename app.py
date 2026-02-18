from flask import (Flask, jsonify, redirect, render_template, request, session,
                   url_for)
from flask_session import Session

app = Flask(__name__)
app.secret_key = "supersecretkey"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

products = [
    {"id": 1, "name": "Architectural Blueprint Pack", "price": 2999},
    {"id": 2, "name": "3D Skyscraper Model", "price": 4999},
    {"id": 3, "name": "Luxury Villa Concept", "price": 7999}
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/products")
def product_page():
    return render_template("products.html", products=products)

@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    if "cart" not in session:
        session["cart"] = []

    for product in products:
        if product["id"] == product_id:
            session["cart"].append(product)
            session.modified = True
            break

    return redirect(url_for("cart"))

@app.route("/cart")
def cart():
    cart_items = session.get("cart", [])
    total = sum(item["price"] for item in cart_items)
    return render_template("cart.html", cart=cart_items, total=total)

@app.route("/remove/<int:index>")
def remove_item(index):
    session["cart"].pop(index)
    session.modified = True
    return redirect(url_for("cart"))

@app.route("/checkout")
def checkout():
    session.pop("cart", None)
    return render_template("checkout.html")

if __name__ == "__main__":
    app.run(debug=True)
