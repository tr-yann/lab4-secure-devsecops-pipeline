"""Regression tests for the safer companion implementation.

The intentionally vulnerable app.py is a SAST fixture and is not imported here.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

IMPLEMENTATION_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(IMPLEMENTATION_DIR))

from secure_app import create_app, create_user  # noqa: E402


@pytest.fixture()
def client(tmp_path):
    database = tmp_path / "users.db"
    app = create_app(database)
    app.config.update(TESTING=True)
    create_user(database, "alice", "Correct-Horse-Battery-42!")
    return app.test_client()


def test_valid_credentials_are_accepted(client):
    response = client.post(
        "/login",
        json={"username": "alice", "password": "Correct-Horse-Battery-42!"},
    )

    assert response.status_code == 200
    assert response.get_json() == {"message": "Authentication verified"}


def test_invalid_password_is_rejected(client):
    response = client.post(
        "/login",
        json={"username": "alice", "password": "wrong-password"},
    )

    assert response.status_code == 401
    assert response.get_json() == {"error": "Invalid credentials"}


def test_unknown_user_is_rejected(client):
    response = client.post(
        "/login",
        json={"username": "unknown", "password": "anything"},
    )

    assert response.status_code == 401


@pytest.mark.parametrize(
    "payload",
    [
        None,
        {},
        {"username": "", "password": "secret"},
        {"username": "alice", "password": ""},
        {"username": 42, "password": "secret"},
    ],
)
def test_invalid_payload_is_rejected(client, payload):
    if payload is None:
        response = client.post("/login", data="not-json", content_type="application/json")
    else:
        response = client.post("/login", json=payload)

    assert response.status_code == 400


def test_sql_injection_payload_does_not_bypass_authentication(client):
    response = client.post(
        "/login",
        json={"username": "' OR '1'='1' --", "password": "anything"},
    )

    assert response.status_code == 401
    assert response.get_json() == {"error": "Invalid credentials"}


def test_health_endpoint_is_available(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
