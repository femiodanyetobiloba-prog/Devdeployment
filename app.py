import os
import time
import psycopg
from flask import Flask, jsonify, request

app = Flask(__name__)


def connect_db():
    return psycopg.connect(
        os.environ["DATABASE_URL"],
        connect_timeout=3
    )


def init_db():
    for attempt in range(15):
        try:
            with connect_db() as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS notes (
                        id SERIAL PRIMARY KEY,
                        note TEXT NOT NULL
                    )
                """)
            return
        except psycopg.OperationalError:
            print("Waiting for database...")
            time.sleep(2)

    raise RuntimeError("Database connection failed")


@app.route("/")
def home():
    return "Welcome to DevDeployment"


@app.route("/notes", methods=["GET"])
def get_notes():
    with connect_db() as conn:
        rows = conn.execute(
            "SELECT note FROM notes ORDER BY id"
        ).fetchall()

    return jsonify([row[0] for row in rows])


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid data"}), 400

    note = data.get("note")

    if not isinstance(note, str) or not note.strip():
        return jsonify({"error": "Note is required"}), 400

    with connect_db() as conn:
        conn.execute(
            "INSERT INTO notes (note) VALUES (%s)",
            (note.strip(),)
        )

    return jsonify({"message": "Note saved"}), 201


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8000)
