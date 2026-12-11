import os
import secrets
from flask import Flask
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from werkzeug.middleware.proxy_fix import ProxyFix
# from flask_migrate import Migrate
from pkg import config
from flask_mail import Mail

csrf = CSRFProtect()
mail = Mail()
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[],
)


def create_app():

    package_root = os.path.dirname(os.path.abspath(__file__))
    app = Flask(
        __name__,
        static_folder=os.path.join(package_root, 'static'),
        static_url_path='/static',
        template_folder=os.path.join(package_root, 'templates'),
        instance_relative_config=True,
    )
    app.config.from_pyfile('config.py', silent=True)

    # SECRET_KEY: never hardcode a real value here — it signs session
    # cookies and CSRF tokens, so a known key lets an attacker forge both.
    if not app.config.get('SECRET_KEY'):
        secret_key = os.environ.get('SECRET_KEY')
        if secret_key:
            app.config['SECRET_KEY'] = secret_key
        elif os.environ.get('FLASK_DEBUG', 'false').lower() in ('1', 'true', 'yes'):
            # Local development only: generate a throwaway key so the app
            # still runs. Sessions/CSRF tokens invalidate on every restart,
            # which is fine for dev but NOT something to rely on in prod.
            app.config['SECRET_KEY'] = secrets.token_hex(32)
            app.logger.warning(
                "No SECRET_KEY set — using a temporary development key. "
                "Set SECRET_KEY via the environment or instance/config.py before deploying."
            )
        else:
            raise RuntimeError(
                "SECRET_KEY is not set. Set it via the environment or instance/config.py "
                "before running this app."
            )
            
            # Cookie hardening. SESSION_COOKIE_SECURE must stay off for local dev
    # (plain http://localhost) or the browser silently refuses to send the
    # session cookie at all — flash messages and sessions would just stop
    # working with no visible error. It's driven by the same FLASK_DEBUG
    # flag as debug mode, so it's on automatically once FLASK_DEBUG=false.
    is_production = os.environ.get('FLASK_DEBUG', 'false').lower() not in ('1', 'true', 'yes')
    app.config['SESSION_COOKIE_SECURE'] = is_production
    app.config['SESSION_COOKIE_HTTPONLY'] = True   # Flask's default; explicit here for clarity
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'  # Flask defaults this to None (unset) — this line is a real change, not just documentation

    app.config['RATELIMIT_STORAGE_URI'] = os.environ.get(
        'RATELIMIT_STORAGE_URI',
        'memory://',
    )

    if os.environ.get('TRUST_PROXY', 'false').lower() in ('1', 'true', 'yes'):
        app.wsgi_app = ProxyFix(
            app.wsgi_app,
            x_for=1,
            x_proto=1,
            x_host=0,
            x_port=0,
            x_prefix=0,
        )

    csrf.init_app(app)
    mail.init_app(app)
    limiter.init_app(app)

    return app


app = create_app()

from pkg import routes
from pkg import form

# from pkg import routes