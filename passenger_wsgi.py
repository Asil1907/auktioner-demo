"""Startfil för webbhotell med Passenger, t.ex. Inleed (Setup Python App)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from flask_app import app as application  # noqa: E402

# Skicka bara inloggningskakan över https
application.config["SESSION_COOKIE_SECURE"] = True
