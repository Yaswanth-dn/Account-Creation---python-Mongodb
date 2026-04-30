from flask import Flask, request, render_template_string
from pymongo import MongoClient
import bcrypt
import os

app = Flask(__name__)

# MongoDB connection
client = MongoClient(os.environ.get("MONGO_URL"))
db = client["user_database"]
users = db["users"]

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Member Login</title>
    <style>
        body {
            margin: 0;
            height: 100vh;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #66bb6a, #2e7d32);;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .card {
            background: rgba(255, 255, 255, 0.1);
            padding: 30px;
            border-radius: 20px;
            width: 320px;
            text-align: center;
            backdrop-filter: blur(15px);
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            color: white;
        }

        .avatar {
            width: 100px;
            height: 100px;
            margin: -70px auto 10px;
            border-radius: 50%;
            overflow: hidden;
            background: #ddd;
            border: 5px solid rgba(255,255,255,0.3);
        }

        .avatar img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }

        h2 {
            margin: 10px 0 20px;
        }

        input {
            width: 90%;
            padding: 12px;
            margin: 10px 0;
            border-radius: 10px;
            border: none;
            outline: none;
            font-size: 14px;
        }

        button {
            width: 90%;
            padding: 12px;
            border-radius: 25px;
            border: none;
            background: white;
            color: #3a4fdc;
            font-weight: bold;
            cursor: pointer;
            margin-top: 10px;
        }

        button:hover {
            background: #f1f1f1;
        }

        .link {
            font-size: 12px;
            margin-top: 10px;
            opacity: 0.8;
        }

        .bottom-text {
            margin-top: 20px;
            font-size: 13px;
        }
    </style>
</head>
<body>

<div class="card">
    <div class="avatar">
        <img src="/static/fimg.jfif" alt="fox">
    </div>

    <h2>Member Login</h2>

    <form method="POST">
        <input type="text" name="name" placeholder="Username" required>
        <input type="email" name="email" placeholder="Email" required>
        <input type="password" name="password" placeholder="Password" required>

        <button type="submit">Create Account</button>
    </form>

    <div class="link">Forgot password?</div>
    <div class="bottom-text">Not a member? CREATE ACCOUNT</div>
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        # Check duplicate email
        if users.find_one({"email": email}):
            return "<h3 style='color:white;text-align:center;'>Email already exists!</h3>"

        # Hash password
        hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        # Store in MongoDB
        users.insert_one({
            "name": name,
            "email": email,
            "password": hashed_pw
        })

        return "<h3 style='color:white;text-align:center;'>Account Created Successfully!</h3>"

    return render_template_string(html)

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)
