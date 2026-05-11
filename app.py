from flask import Flask, jsonify
import mysql.connector
import os
import time

app = Flask(__name__)

def get_db_connection():
    retries = 5
    while retries > 0:
        try:
            conn = mysql.connector.connect(
                host=os.environ.get("DB_HOST", "db"),
                user=os.environ.get("DB_USER", "root"),
                password=os.environ.get("DB_PASSWORD", "example"),
                database=os.environ.get("DB_NAME", "test_db"),
            )
            return conn
        except mysql.connector.Error:
            retries -= 1
            time.sleep(5)
    return None

@app.route("/")
def index():
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM greetings")
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return jsonify(rows)
    return jsonify({"error": "No se pudo conectar a la base de datos"}), 500

if __name__ == "__main__":
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS greetings (id INT AUTO_INCREMENT PRIMARY KEY, message VARCHAR(255));"
        )
        cursor.execute("DELETE FROM greetings")
        cursor.execute("INSERT INTO greetings (message) VALUES ('Hola mundo');")
        connection.commit()
        cursor.close()
        connection.close()
    
    app.run(host="0.0.0.0", port=5000, debug=True)