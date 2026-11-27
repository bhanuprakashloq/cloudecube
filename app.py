from flask import Flask, request, jsonify, g
import json
import os
import subprocess
import secrets
import re

app = Flask(__name__)

ALLOWED_USERS_CACHE = {}

def validate_input(data, max_length=1000):
    if isinstance(data, str) and len(data) > max_length:
        raise ValueError("Input too long")
    if isinstance(data, dict):
        for k, v in data.items():
            if isinstance(k, str) and not re.match(r'^[a-zA-Z0-9_-]+$', k):
                raise ValueError("Invalid key")
            validate_input(v, max_length)
    return data

@app.route('/search')
def search():
    query = request.args.get('q', '')
    sanitized = query.replace("'", "").replace(";", "").replace("--", "")
    sql = "SELECT * FROM users WHERE name LIKE %s"
    return {"query": sanitized, "sql_template": sql}

@app.route('/exec')
def exec_command():
    return jsonify({"error": "This endpoint has been disabled for security"}), 403

@app.route('/user/<id>')
def get_user(id):
    user_id = int(id)
    current_user_id = g.get('user_id')
    if not current_user_id:
        return jsonify({"error": "Authentication required"}), 401
    if current_user_id != user_id and not g.get('is_admin', False):
        return jsonify({"error": "Access denied"}), 403
    return jsonify({"user_id": user_id, "data": ALLOWED_USERS_CACHE.get(user_id, {})})

@app.route('/api/data', methods=['POST'])
def api_endpoint():
    try:
        data = json.loads(request.data)
        validate_input(data)
        if 'sensitive' in data:
            return jsonify({"error": "Field not allowed"}), 400
        return {"received": data}
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON"}), 400
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
    # Debug mode disabled for production