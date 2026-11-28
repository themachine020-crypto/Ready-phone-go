# ROBLOX PORTAL

Небольшой Flask-сайт, который принимает только Roblox-никнейм и отправляет уведомление в Telegram.
Пароли, cookie, session-токены и коды подтверждения не запрашиваются и не пересылаются.
Это независимая форма заявки, а не официальный сайт Roblox.

## 1. Создай Telegram-бота
1. Открой Telegram и найди `@BotFather`.
2. Выполни `/newbot` и сохрани выданный токен.
3. Напиши своему боту `/start`.
4. Узнай свой chat ID (например, через `@userinfobot`) или используй ID нужного чата.
5. Не публикуй токен бота и не отправляй его посторонним.

## 2. Установка
Требуется Python 3.10+.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## 3. Настрой переменные окружения

Скопируй `.env.example` в `.env`, но не загружай `.env` в Git.
Затем задай значения переменных в окружении.

Windows PowerShell:
```powershell
$env:FLASK_SECRET_KEY="длинная-случайная-строка"
$env:TELEGRAM_BOT_TOKEN="токен-от-BotFather"
$env:TELEGRAM_CHAT_ID="твой-chat-id"
python app.py
```

macOS/Linux:
```bash
export FLASK_SECRET_KEY="длинная-случайная-строка"
export TELEGRAM_BOT_TOKEN="токен-от-BotFather"
export TELEGRAM_CHAT_ID="твой-chat-id"
python app.py
```

Открой http://127.0.0.1:5000

## Важно для публикации
- Не запускай Flask debug-сервер в интернете.
- Для публичного размещения используй HTTPS и production WSGI-сервер (например, Waitress или Gunicorn).
- Добавь защиту от спама/rate limiting и настрой безопасные cookie/CSRF для дальнейшего развития.
- Не проси у пользователей пароль Roblox, cookie `.ROBLOSECURITY`, резервные коды или коды 2FA.
- Если нужна настоящая авторизация Roblox, используй официальный OAuth-поток Roblox; пароль должен вводиться только на официальной стороне Roblox.
