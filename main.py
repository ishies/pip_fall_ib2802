from flask import Flask, jsonify, render_template, request
import os
import psycopg2

app = Flask(__name__)

DB_NAME = "railway"
DB_USER = "postgres"
DB_PASSWORD = "HULBmkhgYoezRJPGKfkNhcBjMFVsWRXN"
DB_HOST = "caboose.proxy.rlwy.net"
DB_PORT = "12095"

def get_db_connection():
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )

@app.route("/", methods=["GET", "POST"])
def home():
    greeting = ""
    if request.method == "POST":
        custom_greeting = request.form.get("customGreeting") 
        greeting = custom_greeting
    return render_template("hello_world.html", greeting=greeting)

if __name__ == '__main__':
    app.run(debug=True, port=os.getenv("PORT", default=5000))


@app.route("/db-test", methods=["GET", "POST"])
def db_test():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT NOW() AS server_time;")
    row = cur.fetchone()
    cur.close()
    conn.close()
    return f"Postgres says the time is: {row[0]}"



# def get_db_data():
#     conn = get_db_connection()
#     cur = conn.cursor()
#     cur.execute("SELECT * FROM subway_data")
#     db_data = cur.fetchall()
#     cur.close()
#     conn.close()
#     return db_data
