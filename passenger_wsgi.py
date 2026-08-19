import sys
import os

# Add project folder to path
sys.path.insert(0, os.path.dirname(__file__))

# Import your Flask app instance/factory
from pkg import create_app
application = create_app()