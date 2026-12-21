from flask import Blueprint, jsonify, request

from ..services.user_service import get_user, search_users

bp = Blueprint("users", __name__, url_prefix="/users")


@bp.route("/search")
def search():
    return jsonify(search_users(request.args.get("q", "")))


@bp.route("/<int:user_id>")
def detail(user_id):
    return jsonify(get_user(user_id))
