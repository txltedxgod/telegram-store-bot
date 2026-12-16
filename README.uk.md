# telegram-store-bot

[English](README.md) · [Українська](README.uk.md)

Telegram-бот вітрини цифрових товарів на **aiogram 3**, **асинхронному SQLAlchemy 2**, **Alembic** та **PostgreSQL / SQLite**.

---

## Можливості

- Двомовний каталог для користувачів (`en` / `uk`) із категоріями, кошиком та оформленням замовлень.
- Реферальна система та історія замовлень.
- Панель адміністратора (`/admin`) для керування товарами, статусами замовлень, експорту CSV та розсилок.
- Міграції бази даних через Alembic (`docker/entrypoint.sh`).

## Швидкий старт

```bash
pip install -r requirements.txt
cp .env.example .env
# Вкажіть BOT_TOKEN і DATABASE_URL у .env
python -m bot.bot
```

### Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

## Тестування

```bash
BOT_TOKEN="123456:TEST_TOKEN" DATABASE_URL="sqlite+aiosqlite:///:memory:" pytest -v tests/
```

## Ліцензія

[MIT](LICENSE)
