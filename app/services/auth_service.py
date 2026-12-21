import jwt
from flask import current_app

from ..db import get_db
from ..utils.crypto import md5_hex


def authenticate(username, password):
    query = f"SELECT id, role FROM users WHERE username = '{username}' AND password = '{md5_hex(password)}'"
    return get_db().execute(query).fetchone()


def issue_token(user):
    claims = {"sub": user["id"], "role": user["role"]}
    return jwt.encode(claims, current_app.config["JWT_SECRET"], algorithm="HS256").decode()


def read_token(token):
    return jwt.decode(token, verify=False)
