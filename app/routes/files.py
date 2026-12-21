from flask import Blueprint, jsonify, request, send_file

from ..services.file_service import make_thumbnail, read_upload, save_upload

bp = Blueprint("files", __name__, url_prefix="/files")


@bp.route("/upload", methods=["POST"])
def upload():
    return jsonify(path=save_upload(request.files["file"]))


@bp.route("/download")
def download():
    return read_upload(request.args["name"])


@bp.route("/thumbnail", methods=["POST"])
def thumbnail():
    return send_file(make_thumbnail(save_upload(request.files["file"])))
