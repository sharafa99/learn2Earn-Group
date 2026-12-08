# Password Manager

A command-line password manager built with Python. It supports master-password authentication, password generation, and encrypted local credential storage.

## Features

- Master password verification using PBKDF2-HMAC-SHA256
- Random salt for master-password hashing
- Credential storage encrypted with Fernet
- Encryption key derived from the master password using PBKDF2-HMAC-SHA256
- Secure password generation using Python's `secrets` module
- Add and retrieve credentials by site name

## Requirements

- Python 3.9 or later
- `cryptography`

Install the dependency:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

On first run, create a master password of at least eight characters. Keep it safe: the application does not provide a password-reset or vault-recovery mechanism.

## Project structure

- `main.py` — application interface and authentication flow
- `auth.py` — master-password hashing and verification
- `generator.py` — secure password generation
- `vault.py` — encrypted vault storage

## Security notes

The vault contents are encrypted at rest. The master password is not stored directly. Losing the master password means the encrypted vault cannot be decrypted. This is an educational local application, not a professionally audited password manager. Do not use it as the sole store for critical credentials.
