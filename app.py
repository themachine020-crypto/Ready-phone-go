import os
import re
from datetime import datetime, timezone

import requests
from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "change-this-before-deploying")

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

def notify_telegram(username: str) -> None:
    """Send only the submitted Roblox nickname; never collect passwords."""
    if not BOT_TOKEN or not CHAT_ID:
        raise RuntimeError("Telegram bot is not configured.")
    message = (
        "🟣 Новая заявка ROBLOX PORTAL\n"
        f"Никнейм: {username}\n"
        f"Время (UTC): {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}"
    )
    response = requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": message},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()
    if not data.get("ok"):
        raise RuntimeError("Telegram API returned an error.")

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/submit")
def submit():
    username = request.form.get("username", "").strip()
    # Roblox usernames are typically 3–20 characters; allow letters, digits, and underscore.
    if not re.fullmatch(r"[A-Za-z0-9_]{3,20}", username):
        flash("Введите корректный никнейм (3–20 символов: буквы, цифры или _).", "error")
        return redirect(url_for("index"))

    try:
        notify_telegram(username)
    except Exception:
        app.logger.exception("Could not send Telegram notification")
        flash("Не удалось отправить заявку. Попробуйте позже.", "error")
        return redirect(url_for("index"))

    flash("Заявка отправлена! Пароль не запрашивается и не передаётся.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    # For local testing only. Use a production WSGI server when deploying.
    app.run(host="127.0.0.1", port=5000, debug=False)
