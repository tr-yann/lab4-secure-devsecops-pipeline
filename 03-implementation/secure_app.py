"""Secure companion implementation for the intentionally vulnerable SAST fixture.

This module is a teaching reference, not a production authentication service.
Production deployments must add a mature identity provider, rate limiting,
CSRF protection where applicable, session management, and operational controls.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

from flask import Flask, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash


def _connect(database: str) -> sqlite3.Connection:
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    return connection


def create_app(database: str | Path = "users.db") -> Flask:
    app = Flask(__name__)
    app.config["DATABASE"] = str(database)

    with _connect(app.config["DATABASE"]) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL
            )
            """
        )

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    @app.post("/login")
    def login():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required"}), 400

        username = data.get("username")
        password = data.get("password")
        if not isinstance(username, str) or not username.strip():
            return jsonify({"error": "Username is required"}), 400
        if not isinstance(password, str) or not password:
            return jsonify({"error": "Password is required"}), 400

        with _connect(app.config["DATABASE"]) as connection:
            user = connection.execute(
                "SELECT username, password_hash FROM users WHERE username = ?",
                (username.strip(),),
            ).fetchone()

        if user is None or not check_password_hash(user["password_hash"], password):
            return jsonify({"error": "Invalid credentials"}), 401

        # Do not mint an improvised token here. Authentication tokens should be
        # issued by a configured identity provider with explicit claims/lifetimes.
        return jsonify({"message": "Authentication verified"}), 200

    return app


def create_user(database: str | Path, username: str, password: str) -> None:
    if not username.strip() or not password:
        raise ValueError("username and password must be non-empty")
    with _connect(str(database)) as connection:
        connection.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username.strip(), generate_password_hash(password)),
        )
