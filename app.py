from flask import Flask, render_template
import psycopg2

app = Flask(__name__)

DATABASE_URL = ("postgresql://sales_database_instance_user:xpLCCDVfh62ok9r6s0bpMOi7s6NhXotd@dpg-d9eqcin41pts73fd3pn0-a/sales_database_instance")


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