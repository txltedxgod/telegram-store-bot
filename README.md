# telegram-store-bot

[English](README.md) · [Українська](README.uk.md)

Digital goods storefront bot for Telegram built with **aiogram 3**, **async SQLAlchemy 2**, **Alembic**, and **PostgreSQL / SQLite**.

---

## Features

- Bilingual customer storefront (`en` / `uk`) with category browsing, cart management, and checkout.
- Referral system and order history tracking.
- Admin panel (`/admin`) for product CRUD, order status management, CSV export, and broadcasts.
- Database migrations with Alembic (`docker/entrypoint.sh`).

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
# Set BOT_TOKEN and DATABASE_URL in .env
python -m bot.bot
```

### Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

## Testing

```bash
BOT_TOKEN="123456:TEST_TOKEN" DATABASE_URL="sqlite+aiosqlite:///:memory:" pytest -v tests/
```

## License

[MIT](LICENSE)
