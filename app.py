from flask import Flask, jsonify
import os

app = Flask(__name__)
DATA_DIR = "/data"
COUNTER_FILE = os.path.join(DATA_DIR, "counter.txt")
os.makedirs(DATA_DIR, exist_ok=True)

def read_count():
    try:
        with open(COUNTER_FILE, "r") as f:
            return int((f.read() or "0").strip())
    except:
        return 0

def write_count(n):
    with open(COUNTER_FILE, "w") as f:
        f.write(str(n))

@app.route("/")
def index():
    n = read_count() + 1
    write_count(n)
    return jsonify(message="Hello from Docker!", visits=n)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
