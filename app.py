import os
from flask import Flask, jsonify
app = Flask(__name__)

DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')

@app.route('/')
def hello_world():
    db_info = f"Attempting connection to DB at: {DB_HOST}:{DB_PORT}"
    return f"<h1>Python API is Live!</h1><p>{db_info}</p>"

@app.route('/health')
def health_check():
    return jsonify(status="ok", service="api"), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
