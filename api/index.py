import os
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlencode

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.fspath(project_root))

from pkg import app

class VercelPathMiddleware:
    def __init__(self, flask_app):
        self.flask_app = flask_app

    def __call__(self, environ, start_response):
        query = parse_qsl(environ.get("QUERY_STRING", ""), keep_blank_values=True)
        original_path = next(
            (value for key, value in query if key == "__vercel_path"),
            None,
        )
        if original_path is not None:
            environ["PATH_INFO"] = original_path
            environ["QUERY_STRING"] = urlencode(
                [(key, value) for key, value in query if key != "__vercel_path"]
            )

        script_name = environ.get("SCRIPT_NAME", "")
        for function_prefix in ("/api/index.py", "/api/index"):
            if script_name == function_prefix:
                environ["SCRIPT_NAME"] = ""
                break
            if script_name.endswith(function_prefix):
                environ["SCRIPT_NAME"] = script_name[:-len(function_prefix)]
                break

        return self.flask_app(environ, start_response)


application = VercelPathMiddleware(app)
app = application
