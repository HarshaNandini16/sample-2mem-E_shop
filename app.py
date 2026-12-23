from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
    return "welcome to My project"
@app.route("/login")
def login():
    return "login coming soon"
@app.route("/products")
def products():
    return "products coming soon"
@app.route("/cart")
def cart():
    return "Cart coming soon"
if __name__ == "__main__":
    app.run(debug=True)
