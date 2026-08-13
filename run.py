import os
from dotenv import load_dotenv

load_dotenv()  # reads .env into the environment before pkg reads any env vars

from pkg import app

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'false').lower() in ('1', 'true', 'yes')
    port = int(os.environ.get('PORT', 7500))
    app.run(debug=debug_mode, port=port)