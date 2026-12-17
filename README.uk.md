# telegram-store-bot

[English](README.md) · [Українська](README.uk.md)

[![CI](https://github.com/txltedxgod/telegram-store-bot/actions/workflows/ci.yml/badge.svg)](https://github.com/txltedxgod/telegram-store-bot/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-3DA639.svg)

Telegram-бот вітрини цифрових товарів на **aiogram 3**, **асинхронному SQLAlchemy 2**, **Alembic** та **PostgreSQL / SQLite**.

## Ключові особливості

- **Чітка структура на Python** — основні компоненти зосереджені в `Dockerfile`.
- **Автоматична перевірка** — локальні тести та GitHub Actions CI.

---

## Архітектура

```mermaid
flowchart LR
    CLI[Клієнт / HTTP] --> API[FastAPI / Точка входу]
    API --> SVC[Основна логіка та сховище]
```

## Структура проєкту

```text
Dockerfile
alembic/ (env.py, script.py.mako, versions)
alembic.ini
assets/ (avatar.jpg, avatar.png, catalog.gif, welcome.gif...)
bot/ (__init__.py, bot.py, config.py, database...)
build_ua_banner.py
docker/ (entrypoint.sh)
docker-compose.yml
pytest.ini
requirements.txt
scripts/ (check_replacements.py, dedup.py, fetch_emojis.py, live_emoji_check.py...)
tests/ (__init__.py, conftest.py, test_keyboards.py, test_services.py...)
```

## Швидкий старт

```bash
pip install -r requirements.txt
python -m bot.bot
```

### Docker Compose

```bash
docker compose up --build
```

## Тестування

```bash
BOT_TOKEN="123456:TEST_TOKEN" DATABASE_URL="sqlite+aiosqlite:///:memory:" pytest -v tests/
```

## Ліцензія

[MIT](LICENSE)
