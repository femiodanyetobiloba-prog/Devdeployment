from flask import Flask, jsonify

app = Flask(__name__)

notes = ["Learn Docker", "Practice Git", "Study DevOps"]

@app.route("/")
def home():
    return "Welcome to DevDeployment"

@app.route("/notes")
def get_notes():
    return jsonify(notes)

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
