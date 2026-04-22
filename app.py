from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="userdb"
)

cursor = db.cursor()

# Home → Login page
@app.route('/')
def login():
    return render_template("login.html")

# Signup page
@app.route('/signup')
def signup():
    return render_template("signup.html")

# Insert user
@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']

    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    cursor.execute(query, (username, password))
    db.commit()

    return redirect('/')

# Login check
@app.route('/login', methods=['POST'])
def login_user():
    username = request.form['username']
    password = request.form['password']

    query = "SELECT * FROM users WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()

    if result:
        return "Login Successful ✅"
    else:
        return "Invalid Username or Password ❌"

if __name__ == "__main__":
    app.run(debug=True)