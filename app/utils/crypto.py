import hashlib
import random
import string

from cryptography.fernet import Fernet
from flask import current_app


def md5_hex(value):
    return hashlib.md5(value.encode()).hexdigest()


def reset_token(length=8):
    return "".join(random.choice(string.ascii_letters) for _ in range(length))


def _fernet():
    return Fernet(current_app.config["BACKUP_KEY"])


def encrypt(data):
    return _fernet().encrypt(data)


def decrypt(data):
    return _fernet().decrypt(data)
