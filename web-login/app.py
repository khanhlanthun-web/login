from flask import Flask, render_template, request, redirect, session
from flask_bcrypt import Bcrypt

app = Flask(name)
app.secret_key = "abc123"
bcrypt = Bcrypt(app)

users = {}

@app.route('/')
def home():
    if "user" in session:
        return render_template("home.html", user=session["user"])
    return redirect("/login")

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        hashed = bcrypt.generate_password_hash(password).decode('utf-8')
        users[username] = hashed

        return redirect('/login')

    return render_template("register.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in users and bcrypt.check_password_hash(users[username], password):
            session["user"] = username
            return redirect("/")
        return "Sai tài khoản hoặc mật khẩu"

    return render_template("login.html")

@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect("/login")

if name == "main":
    app.run(host="0.0.0.0", port=10000)
