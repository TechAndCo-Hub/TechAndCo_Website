import os
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.fspath(project_root))

from pkg import app

application = app
