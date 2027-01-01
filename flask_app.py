import os
import time
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask
from database import init_db
from myblueprints.auctions.auctions_routes import auctions_bp
from security import init_security

# Lösenord och nycklar läses från .env (se .env.example)
load_dotenv(Path(__file__).resolve().parent / ".env")

# Sluttider är svensk tid, även om servern står på UTC (tzset finns inte på Windows)
if hasattr(time, "tzset"):
    os.environ["TZ"] = "Europe/Stockholm"
    time.tzset()

app = Flask(__name__)

for name in ("SECRET_KEY", "ADMIN_USERNAME", "ADMIN_PASSWORD"):
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"{name} saknas. Kopiera .env.example till .env och fyll i den.")
    app.config[name] = value

init_security(app)
app.register_blueprint(auctions_bp)

init_db(app)

if __name__ == "__main__":
    app.run(debug=True)
