from flask import Flask, render_template

app = Flask(__name__)

@app.route("/menu")
def menu():
    menu_data = {
        "Starters": [
            {"name": "Caesar Salad", "image": "salad.webp", "available": True},
            {"name": "Bruschetta", "image": "bruschetta.jpg", "available": False}
        ],
        "Main Courses": [
            {"name": "Grilled Steak", "image": "steak.webp", "available": True},
            {"name": "Spaghetti Bolognese", "image": "speghetti.jpg", "available": True}
        ],
        "Desserts": [
            {"name": "Chocolate Cake", "image": "cake.webp", "available": False},
            {"name": "Vanilla Ice Cream", "image": "vennila_icecream.jpg", "available": True}
        ]
    }
    return render_template("menu.html", menu=menu_data)

if __name__ == "__main__":
    app.run(debug=False)
