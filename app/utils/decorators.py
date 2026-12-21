from functools import wraps

from flask import jsonify, request

from ..services.auth_service import read_token


def login_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        token = request.headers.get("Authorization", "").replace("Bearer ", "")
        if not token or read_token(token).get("role") != "admin":
            return jsonify(error="admin only"), 403
        return view(*args, **kwargs)

    return wrapper
