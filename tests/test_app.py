import pytest
from src import database


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    db_file = tmp_path / "test_healthtrack.db"
    monkeypatch.setattr(database, "DB_PATH", db_file)
    database.initialize_database()
    return db_file


def test_password_hashing():
    hashed = database.hash_password("test123")
    assert database.verify_password("test123", hashed)
    assert not database.verify_password("wrong123", hashed)


def test_user_registration(test_db):
    success, message = database.register_user(
        "Ashok", "ashok@example.com", "test123"
    )
    assert success
    assert message == "Account created successfully."


def test_duplicate_registration(test_db):
    database.register_user("Ashok", "ashok@example.com", "test123")

    success, message = database.register_user(
        "Ashok", "ashok@example.com", "test123"
    )
    assert not success
    assert "already exists" in message


def test_user_authentication(test_db):
    database.register_user("Ashok", "ashok@example.com", "test123")

    user = database.authenticate_user("ASHOK@example.com", "test123")
    assert user["name"] == "Ashok"
    assert user["email"] == "ashok@example.com"

    assert database.authenticate_user(
        "ashok@example.com", "wrong123"
    ) is None


def test_prediction_history_and_clear(test_db):
    email = "ashok@example.com"

    predictions = [
        {"condition": "Flu-like", "confidence": 56.0},
        {"condition": "Fatigue-like", "confidence": 24.5},
        {"condition": "Common Cold-like", "confidence": 12.5},
    ]

    database.save_prediction(email, ["fever", "cough"], predictions)

    history = database.get_prediction_history(email)
    assert len(history) == 1
    assert history[0]["symptoms"] == "fever, cough"
    assert history[0]["predictions"] == predictions

    assert database.get_prediction_count(email) == 1

    database.clear_prediction_history(email)

    assert database.get_prediction_count(email) == 0
    assert database.get_prediction_history(email) == []
