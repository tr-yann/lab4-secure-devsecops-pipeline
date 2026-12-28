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


def test_login_rejects_sql_injection_authentication_bypass(tmp_path):
    database = tmp_path / "users.db"
    create_app(database)
    create_user(database, "alice", "correct-horse-battery-staple")
    app = create_app(database)
    app.config.update(TESTING=True)
    response = app.test_client().post(
        "/login",
        json={"username": "' OR 1=1 --", "password": "wrong"},
    )
    assert response.status_code == 401
    assert response.get_json() == {"error": "Invalid credentials"}


def test_password_is_stored_as_a_one_way_hash_not_plaintext(tmp_path):
    import sqlite3
    from werkzeug.security import check_password_hash

    database = tmp_path / "users.db"
    create_app(database)
    password = "correct-horse-battery-staple"
    create_user(database, "alice", password)
    with sqlite3.connect(database) as connection:
        stored = connection.execute(
            "SELECT password_hash FROM users WHERE username = ?", ("alice",)
        ).fetchone()[0]
    assert stored != password
    assert check_password_hash(stored, password)


def test_authentication_response_does_not_issue_an_improvised_token(tmp_path):
    database = tmp_path / "users.db"
    create_app(database)
    create_user(database, "alice", "correct-horse-battery-staple")
    app = create_app(database)
    app.config.update(TESTING=True)
    response = app.test_client().post(
        "/login",
        json={"username": "alice", "password": "correct-horse-battery-staple"},
    )
    assert response.status_code == 200
    assert "token" not in response.get_json()
    assert "Authorization" not in response.headers


def test_health_endpoint_does_not_disclose_runtime_details(tmp_path):
    app = create_app(tmp_path / "users.db")
    app.config.update(TESTING=True)
    payload = app.test_client().get("/health").get_json()
    assert payload == {"status": "ok"}
    assert not {"version", "environment", "database", "secret"} & set(payload)
