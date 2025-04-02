from flask import Blueprint, send_from_directory

bp = Blueprint("qazaqbatyr", __name__, url_prefix="/qazaqbatyr")
@bp.route('/')
def index():
    return send_from_directory('qazaqbatyr/', "index.html")
@bp.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory("qazaqbatyr/", filename)