import os
from flask import Flask, jsonify
from dotenv import load_dotenv
from db import get_db_connection

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-me")

@app.get("/")
def home():
    return jsonify({"status": "ok", "app": "AddictRestaurant"})

@app.get("/health/db")
def health_db():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1 AS ok")
            row = cur.fetchone()
    return jsonify({"db": "connected", "result": row})

if __name__ == "__main__":
    app.run(debug=True)
