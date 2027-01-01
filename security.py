"""Skydd mot förfalskade formulär (CSRF) och för många försök."""
import secrets
from hmac import compare_digest

from flask import flash, redirect, request, session

from database import get_db


def csrf_token():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return session["csrf_token"]


def check_csrf():
    """Neka POST som inte kommer från sidans egna formulär"""
    if request.method != "POST":
        return None
    expected = session.get("csrf_token", "")
    sent = request.form.get("csrf_token", "")
    if expected and compare_digest(expected.encode(), sent.encode()):
        return None
    flash("Sidan var för gammal. Försök igen.")
    return redirect("/")


def init_security(app):
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    app.jinja_env.globals["csrf_token"] = csrf_token
    app.before_request(check_csrf)


def too_many_attempts(kind, limit, minutes):
    """Sant om besökaren har gjort för många försök den senaste tiden"""
    db = get_db()
    # Gamla rader tas bort, så att IP-adresser inte sparas i onödan
    db.execute("DELETE FROM attempts WHERE created_at <= datetime('now', '-1 hour')")
    db.commit()
    count = db.execute(
        """
        SELECT COUNT(*) FROM attempts
        WHERE kind = ? AND ip = ? AND created_at > datetime('now', '-' || ? || ' minutes')
        """,
        (kind, request.remote_addr, minutes)
    ).fetchone()[0]
    return count >= limit


def record_attempt(kind):
    db = get_db()
    db.execute(
        "INSERT INTO attempts (kind, ip, created_at) VALUES (?, ?, datetime('now'))",
        (kind, request.remote_addr)
    )
    db.commit()


def clear_attempts(kind):
    db = get_db()
    db.execute("DELETE FROM attempts WHERE kind = ? AND ip = ?", (kind, request.remote_addr))
    db.commit()
