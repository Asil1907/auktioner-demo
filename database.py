import sqlite3
from pathlib import Path
from flask import g

# Sökvägar utgår från den här filen, så appen fungerar oavsett
# vilken mapp den startas från.
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "auction.db"
SCHEMA = BASE_DIR / "schema.sql"

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    db = g.pop("db", None)
    if db:
        db.close()

def init_db(app):
    app.teardown_appcontext(close_db)
    with app.app_context():
        db = get_db()
        # Kontrollera om tabellerna redan finns
        tables = db.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='auctions'"
        ).fetchone()

        # Kör bara schema.sql om tabellerna inte finns
        if not tables:
            db.executescript(SCHEMA.read_text(encoding="utf-8"))

        # Räknar inloggningsförsök och bud per besökare (se security.py)
        db.execute(
            "CREATE TABLE IF NOT EXISTS attempts (kind TEXT NOT NULL, ip TEXT, created_at TEXT NOT NULL)"
        )
        db.commit()

        # Äldre databaser saknar kolumnen is_demo
        columns = [row["name"] for row in db.execute("PRAGMA table_info(auctions)")]
        if "is_demo" not in columns:
            db.execute("ALTER TABLE auctions ADD COLUMN is_demo INTEGER DEFAULT 0")
            db.commit()
