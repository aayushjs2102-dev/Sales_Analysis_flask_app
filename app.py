import os
from flask import Flask, render_template
import psycopg2

app = Flask(__name__)

DATABASE_URL = os.environ["DATABASE_URL"]

def get_users():
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, username, email, created_at
        FROM users
        ORDER BY id;
    """)

    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return users


@app.route("/")
def index():
    users = get_users()
    return render_template("index.html", users=users)


if __name__ == "__main__":
    app.run(debug=True)