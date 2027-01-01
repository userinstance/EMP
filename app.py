from flask import Flask, render_template, redirect
from models import db
app = Flask(__name__)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///EMP.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize database
db.init_app(app)

@app.route("/")
def home():
    return render_template('home.html')

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)