from fastapi import FastAPI
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from werkzeug.serving import run_simple
from a2wsgi import ASGIMiddleware

from main import app as main_app # Flask app
from shop import app as shop_app # FastAPI app

shop_wsgi = ASGIMiddleware(shop_app)

application = DispatcherMiddleware(main_app, {
	'/shop': shop_wsgi})

if __name__ == '__main__':
    run_simple('127.0.0.1', 5000, application, use_reloader=True, use_debugger=True, use_evalex=True)
