from flask import Blueprint, send_from_directory, request
from flask_cors import CORS

import json as js


bp = Blueprint("finance", __name__, url_prefix="/finance")

# CORS(bp, resources={r"/api/*": {"origins": ["https://muhammedeveloper1.pythonanywhere.com","http://127.0.0.1:5000"]}})

@bp.route("/")
def index():
	return send_from_directory("finance", "index.html")

@bp.route("/api/<string:api>/")
def getCategoryes(api):
	with open("finance/json.json","r") as f:
		json = js.load(f)
	return json

@bp.route("/<string:file_name>")
def get_static_files(file_name):
	return send_from_directory("finance", file_name)