import sys
import os

# Add project folder to path
sys.path.insert(0, os.path.dirname(__file__))

# Import the fully initialized application with routes and extensions registered.
from pkg import app

application = app