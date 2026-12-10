from flask import Flask, request, jsonify
import sqlite3
import hashlib

app = Flask(__name__)

# INTENTIONAL VULNERABILITY FOR SAST DEMO:
# Hardcoded secret (Gitleaks will catch this)
API_KEY = "fake_stripe_key_for_testing_purposes"

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    # INTENTIONAL VULNERABILITY FOR SAST DEMO:
    # Weak hashing algorithm (Semgrep will catch this)
    password_hash = hashlib.md5(password.encode()).hexdigest()
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # INTENTIONAL VULNERABILITY FOR SAST DEMO:
    # SQL Injection (Semgrep will catch this)
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password_hash}'"
    cursor.execute(query)
    
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return jsonify({"message": "Login successful", "token": "dummy-jwt-token"}), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401

if __name__ == '__main__':
    # INTENTIONAL VULNERABILITY FOR SAST DEMO:
    # Running with debug=True in production (Semgrep will catch this)
    app.run(debug=True, host='0.0.0.0')