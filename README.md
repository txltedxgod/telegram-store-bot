# Telegram Store Bot

[English](README.md) · [Українська](README.uk.md)

[![CI](https://github.com/txltedxgod/telegram-store-bot/actions/workflows/ci.yml/badge.svg)](https://github.com/txltedxgod/telegram-store-bot/actions/workflows/ci.yml)

A Telegram e-commerce bot built with **aiogram 3**, **PostgreSQL**, **SQLAlchemy**, and **Alembic**. Includes a product catalog, interactive cart, FSM checkout flow, promo codes, referral tracking, and an admin panel.

<p align="center">
  <img src="assets/catalog.gif" alt="Telegram Store Bot Catalog Demo" width="580" />
</p>

## Features

- Bilingual bot interface (`en` / `uk`) selectable on start
- Product catalog with categories and pagination
- Cart management, promo codes, and FSM-driven order checkout
- Referral tracking (`/ref`) and order history
- Admin panel for catalog management, broadcasts, and order status updates

## Quick start

```bash
cp .env.example .env
docker compose up --build
```

## Tests

```bash
pytest
```

## License

[MIT](LICENSE)
