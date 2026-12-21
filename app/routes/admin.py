from flask import Blueprint, jsonify, request

from ..services.backup_service import create_backup, restore_backup
from ..services.config_service import load_settings, parse_xml, parse_yaml
from ..services.network_service import run_ping
from ..utils.decorators import login_required

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/ping")
@login_required
def ping():
    return run_ping(request.args.get("host", "127.0.0.1"))


@bp.route("/import-config", methods=["POST"])
@login_required
def import_config():
    return jsonify(parse_yaml(request.data))


@bp.route("/import-settings", methods=["POST"])
@login_required
def import_settings():
    return jsonify(load_settings(request.data))


@bp.route("/import-xml", methods=["POST"])
@login_required
def import_xml():
    return jsonify(parse_xml(request.data))


@bp.route("/backup", methods=["POST"])
@login_required
def backup():
    return jsonify(path=create_backup(request.get_json(force=True)))


@bp.route("/restore", methods=["POST"])
@login_required
def restore():
    return jsonify(restore_backup(request.data))
