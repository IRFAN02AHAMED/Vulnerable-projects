from flask import Blueprint, request

from ..services.network_service import fetch_url

bp = Blueprint("proxy", __name__, url_prefix="/proxy")


@bp.route("/fetch")
def fetch():
    return fetch_url(request.args["url"])
