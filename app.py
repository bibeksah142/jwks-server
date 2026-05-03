from flask import Flask, request, jsonify
from db import get_db, init_db
from auth import generate_password, hash_password
from crypto import encrypt_private_key
from rate_limiter import is_rate_limited
from argon2 import PasswordHasher

app = Flask(__name__)
ph = PasswordHasher()

init_db()

# =========================
# REGISTER
# =========================
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get("username")
    email = data.get("email")

    password = generate_password()
    password_hash = hash_password(password)

    conn = get_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, password_hash)
        )
        conn.commit()
    except Exception as e:
        conn.close()
        return jsonify({"error": str(e)}), 400

    conn.close()
    return jsonify({"password": password}), 201


# =========================
# AUTH
# =========================
@app.route("/auth", methods=["POST"])
def auth():
    ip = request.remote_addr

    if is_rate_limited(ip):
        return jsonify({"error": "Too many requests"}), 429

    data = request.json
    username = data.get("username")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()

    if not user:
        return jsonify({"error": "User not found"}), 404

    user_id = user[0]

    # Log successful request
    cursor.execute(
        "INSERT INTO auth_logs (request_ip, user_id) VALUES (?, ?)",
        (ip, user_id)
    )
    conn.commit()

    return jsonify({"message": "Authenticated"}), 200


# =========================
# STORE ENCRYPTED KEY
# =========================
@app.route("/store-key", methods=["POST"])
def store_key():
    data = request.json
    private_key = data.get("key")

    if not private_key:
        return jsonify({"error": "Missing key"}), 400

    encrypted = encrypt_private_key(private_key)

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO keys (encrypted_key) VALUES (?)",
        (encrypted,)
    )
    conn.commit()

    return jsonify({"message": "Key stored securely"}), 201


if __name__ == "__main__":
    app.run(debug=True)