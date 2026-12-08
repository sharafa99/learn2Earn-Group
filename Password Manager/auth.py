import hashlib
import hmac
import json
import secrets
from pathlib import Path

ITERATIONS = 600_000


def create_auth(password):
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return {"salt": salt.hex(), "password_hash": password_hash.hex()}


def verify_master_password(password, auth_data):
    try:
        salt = bytes.fromhex(auth_data["salt"])
        expected = bytes.fromhex(auth_data["password_hash"])
    except (KeyError, ValueError, TypeError):
        return False
    actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return hmac.compare_digest(actual, expected)


def load_auth(file_name):
    path = Path(file_name)
    if not path.exists():
        return {}
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        print("Authentication file could not be read.")
        return {}


def save_auth(auth_data, file_name):
    with Path(file_name).open("w", encoding="utf-8") as file:
        json.dump(auth_data, file, indent=4)
