from fastapi import FastAPI
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from asgi2wsgi import ASGI2WSGI

from main import app as main_app # Flask app
from shop import app as shop_app # FastAPI app

shop_wsgi = ASGI2WSGI(shop_app)
main_app.wsgi_app = DispatcherMiddleware(main_app.wsgi_app,{'/shop': shop_wsgi})

application = main_app.wsgi_app

if __name__ == '__main__':
    application.run()