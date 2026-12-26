from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    data_dir = os.environ.get("DATA_DIR", "/tmp/flask-data")
    os.makedirs(data_dir, exist_ok=True)

    return jsonify({
        "message": "NEW GREETING : Hello from Jenkins Pipeline! again",
        "data_dir": data_dir
    })
