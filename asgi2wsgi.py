# asgi2wsgi.py
import asyncio
from io import BytesIO
from urllib.parse import unquote

class ASGI2WSGI:
    def __init__(self, app):
        self.app = app

    def __call__(self, environ, start_response):
        body = environ["wsgi.input"].read(int(environ.get("CONTENT_LENGTH", 0) or 0))
        scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "method": environ["REQUEST_METHOD"],
            "headers": [(k.encode(), v.encode()) for k, v in environ.items() if k.startswith("HTTP_")],
            "path": unquote(environ["PATH_INFO"]),
            "query_string": environ["QUERY_STRING"].encode(),
            "server": (environ["SERVER_NAME"], int(environ["SERVER_PORT"])),
            "client": (environ["REMOTE_ADDR"], int(environ.get("REMOTE_PORT", 0))),
            "scheme": environ["wsgi.url_scheme"],
        }

        async def receive():
            return {"type": "http.request", "body": body, "more_body": False}

        async def send(message):
            nonlocal response
            if message["type"] == "http.response.start":
                status = message["status"]
                headers = [(k.decode(), v.decode()) for k, v in message["headers"]]
                response["status"] = status
                response["headers"] = headers
            elif message["type"] == "http.response.body":
                response["body"].write(message.get("body", b""))

        response = {"status": 500, "headers": [], "body": BytesIO()}

        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(self.app(scope, receive, send))

        start_response(f"{response['status']} OK", response["headers"])
        return [response["body"].getvalue()]
