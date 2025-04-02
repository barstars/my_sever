from flask import Blueprint, send_from_directory

bp = Blueprint("tests", __name__, url_prefix="/tests")

@bp.route("/")
def index():
    return send_from_directory("tests", "index.html")

@bp.route("/<path:filename>")
def tests_static(filename):
    return send_from_directory("tests", filename)
