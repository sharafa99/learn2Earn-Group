import base64
import json
import os
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

ITERATIONS = 600_000


def derive_key(master_password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS
    )
    return base64.urlsafe_b64encode(kdf.derive(master_password.encode()))


def load_vault(file_name, master_password):
    path = Path(file_name)
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as file:
            stored = json.load(file)
        salt = bytes.fromhex(stored["salt"])
        token = stored["vault"]
        decrypted = Fernet(derive_key(master_password, salt)).decrypt(token.encode())
        data = json.loads(decrypted.decode())
        if not isinstance(data, list):
            raise ValueError("Vault data must be a list.")
        return data
    except InvalidToken:
        raise ValueError("Unable to decrypt the vault. Check the master password or vault file.")
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise ValueError(f"Vault could not be loaded: {error}") from error


def save_vault(vault, file_name, master_password):
    path = Path(file_name)
    salt = os.urandom(16)
    encrypted = Fernet(derive_key(master_password, salt)).encrypt(
        json.dumps(vault).encode()
    ).decode()
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump({"salt": salt.hex(), "vault": encrypted}, file, indent=4)
    temporary_path.replace(path)
