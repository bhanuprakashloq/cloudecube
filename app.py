from flask import Flask, request
import json
import os
import subprocess

app = Flask(__name__)

@app.route('/search')
def search():
    query = request.args.get('q', '')
    # SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE name LIKE '%{query}%'"
    return query

@app.route('/exec')
def exec_command():
    cmd = request.args.get('cmd', '')
    # Command injection vulnerability
    result = subprocess.check_output(cmd, shell=True)
    return result

@app.route('/user/<id>')
def get_user(id):
    # IDOR - no authorization check
    user_id = int(id)
    return f"User {user_id} data"

@app.route('/api/data', methods=['POST'])
def api_endpoint():
    data = json.loads(request.data)
    # No input validation
    return {"received": data}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    # Running in debug mode in production