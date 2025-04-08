from fastapi import FastAPI
from fastapi.middleware.wsgi import WSGIMiddleware
from asgi2wsgi import ASGI2WSGI

from main_flask import app as flask_app

app = FastAPI()

# Встраиваем Flask-приложение внутрь FastAPI
app.mount("/", WSGIMiddleware(flask_app))

# Для локального запуска
if __name__ == "__main__":
    import subprocess
    subprocess.run(["uvicorn", "main:app", "--reload"])
else:
	application = ASGI2WSGI(app)