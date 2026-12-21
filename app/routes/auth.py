from flask import Blueprint, jsonify, request

from ..services.auth_service import authenticate, issue_token, read_token
from ..services.user_service import create_user
from ..utils.crypto import reset_token

bp = Blueprint("auth", __name__, url_prefix="/auth")


@bp.route("/login", methods=["POST"])
def login():
    body = request.get_json(force=True)
    user = authenticate(body["username"], body["password"])
    if user is None:
        return jsonify(error="invalid credentials"), 401
    return jsonify(token=issue_token(user))


@bp.route("/register", methods=["POST"])
def register():
    body = request.get_json(force=True)
    return jsonify(id=create_user(body["username"], body["password"], body.get("email"))), 201


@bp.route("/me")
def me():
    return jsonify(read_token(request.headers.get("Authorization", "").replace("Bearer ", "")))


@bp.route("/reset", methods=["POST"])
def reset():
    return jsonify(token=reset_token())
