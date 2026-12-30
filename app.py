from flask import Flask, render_template, request, redirect, session
from config import TAX_RATE
from models import Product

app = Flask(__name__)
app.secret_key = "shop-study-key"
cart = [Product("Алма", 700, 2), Product("Сүт", 550, 1)]


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        if request.form["user"] == "admin" and request.form["password"] == "1234":
            session["user"] = "admin"
            return redirect("/")
        error = "Логин немесе пароль қате"
    return render_template("login.html", error=error)


@app.route("/", methods=["GET", "POST"])
def index():
    if "user" not in session:
        return redirect("/login")
    if request.method == "POST":
        f = request.form
        cart.append(Product(f["name"], int(f["price"]), int(f["qty"])))
        return redirect("/")
    subtotal = sum(p._price * p._qty for p in cart)
    tax = subtotal * TAX_RATE / 100
    return render_template("index.html", cart=cart, rate=TAX_RATE,
                           subtotal=subtotal, total=subtotal + tax)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
