import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "03-implementation"))
from secure_app import create_app, create_user


def test_login_uses_password_hash_and_accepts_valid_credentials(tmp_path):
    database = tmp_path / "users.db"
    create_app(database)
    create_user(database, "alice", "correct-horse-battery-staple")
    app = create_app(database)
    app.config.update(TESTING=True)
    client = app.test_client()

    response = client.post(
        "/login",
        json={"username": "alice", "password": "correct-horse-battery-staple"},
    )

    assert response.status_code == 200
    assert response.get_json() == {"message": "Authentication verified"}


def test_login_rejects_invalid_credentials(tmp_path):
    database = tmp_path / "users.db"
    app = create_app(database)
    client = app.test_client()

    response = client.post("/login", json={"username": "alice", "password": "wrong"})

    assert response.status_code == 401


def test_login_rejects_non_json_payload(tmp_path):
    database = tmp_path / "users.db"
    app = create_app(database)
    client = app.test_client()

    response = client.post("/login", data="username=alice")

    assert response.status_code == 400
