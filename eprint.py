from flask import Blueprint, send_from_directory

bp = Blueprint("eprint", __name__, url_prefix="/eprint")

@bp.route("/")
def index():
    return send_from_directory("eprint", "index.html")
@bp.route("/pdf")
def pdf():
    return send_from_directory("eprint", "printpdf.html")