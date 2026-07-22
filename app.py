import os
import sys

# Ensure repository root is in sys.path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'livelocationtracker.settings')

from livelocationtracker.wsgi import application

# Fallback for platforms defaulting to 'gunicorn app:app' or 'app'
app = application
