# telegram-store-bot

[English](README.md) · [Українська](README.uk.md)

[![CI](https://github.com/txltedxgod/telegram-store-bot/actions/workflows/ci.yml/badge.svg)](https://github.com/txltedxgod/telegram-store-bot/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-3DA639.svg)

Digital goods storefront bot for Telegram built with **aiogram 3**, **async SQLAlchemy 2**, **Alembic**, and **PostgreSQL / SQLite**.

## Highlights

- **Focused Python codebase** — structured around `Dockerfile`.
- **Automated verification** — includes local checks and GitHub Actions CI.

---

## Architecture

```mermaid
flowchart LR
    CLI[Client / HTTP] --> API[FastAPI / App Entrypoint]
    API --> SVC[Core Logic & Storage]
```

## Project layout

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

## Quick start

```bash
pip install -r requirements.txt
python -m bot.bot
```

### Docker Compose

```bash
docker compose up --build
```

## Testing

```bash
BOT_TOKEN="123456:TEST_TOKEN" DATABASE_URL="sqlite+aiosqlite:///:memory:" pytest -v tests/
```

## License

[MIT](LICENSE)
