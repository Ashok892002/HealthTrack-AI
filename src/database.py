
import sqlite3
import hashlib
import secrets
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "healthtrack.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS prediction_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_email TEXT NOT NULL,
                symptoms TEXT NOT NULL,
                predictions TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()


def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        200000
    ).hex()

    return f"{salt}${password_hash}"


def verify_password(password, stored_hash):
    try:
        salt, original_hash = stored_hash.split("$")
        return hash_password(password, salt) == stored_hash
    except (ValueError, AttributeError):
        return False


def register_user(name, email, password):
    try:
        password_hash = hash_password(password)

        with get_connection() as conn:
            conn.execute(
                """
                INSERT INTO users (name, email, password_hash)
                VALUES (?, ?, ?)
                """,
                (name.strip(), email.strip().lower(), password_hash)
            )

        return True, "Account created successfully."

    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."


def authenticate_user(email, password):
    with get_connection() as conn:
        user = conn.execute(
            """
            SELECT name, email, password_hash
            FROM users
            WHERE email = ?
            """,
            (email.strip().lower(),)
        ).fetchone()

    if user and verify_password(password, user[2]):
        return {
            "name": user[0],
            "email": user[1]
        }

    return None


def save_prediction(user_email, symptoms, predictions):
    import json

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO prediction_history
            (user_email, symptoms, predictions)
            VALUES (?, ?, ?)
            """,
            (
                user_email.strip().lower(),
                ", ".join(symptoms),
                json.dumps(predictions)
            )
        )


def get_prediction_history(user_email):
    import json

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT symptoms, predictions, created_at
            FROM prediction_history
            WHERE user_email = ?
            ORDER BY id DESC
            """,
            (user_email.strip().lower(),)
        ).fetchall()

    history = []

    for symptoms, predictions, created_at in rows:
        history.append({
            "symptoms": symptoms,
            "predictions": json.loads(predictions),
            "date": created_at
        })

    return history


def clear_prediction_history(user_email):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM prediction_history WHERE user_email = ?",
            (user_email.strip().lower(),)
        )


def get_prediction_count(user_email):
    with get_connection() as conn:
        result = conn.execute(
            """
            SELECT COUNT(*)
            FROM prediction_history
            WHERE user_email = ?
            """,
            (user_email.strip().lower(),)
        ).fetchone()

    return result[0]
