from flask import Blueprint, jsonify, render_template, render_template_string, request

bp = Blueprint("pages", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/health")
def health():
    return jsonify(status="ok")


@bp.route("/hello")
def hello():
    return render_template_string("<h1>Hello " + request.args.get("name", "world") + "</h1>")


@bp.route("/profile/<name>")
def profile(name):
    return render_template("profile.html", name=name, bio=request.args.get("bio", ""))
