import sys
import os

# Add the backend directory to the sys.path to allow absolute imports from 'app'
backend_path = os.path.join(os.path.dirname(__file__), '..', 'backend')
sys.path.append(backend_path)

from app.main import app

# Vercel needs the app to be available as a variable named 'app'
# which we already have from the import above.
