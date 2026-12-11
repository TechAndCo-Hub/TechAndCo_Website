import os
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.fspath(project_root))

from pkg import app

class VercelPathMiddleware:
    def __init__(self, flask_app):
        self.flask_app = flask_app

    def __call__(self, environ, start_response):
        path_info = environ.get("PATH_INFO", "")
        for function_prefix in ("/api/index.py", "/api/index"):
            if path_info == function_prefix:
                environ["PATH_INFO"] = "/"
                break
            if path_info.startswith(function_prefix + "/"):
                environ["PATH_INFO"] = path_info[len(function_prefix):]
                break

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
