# Telegram Store Bot

[English](README.md) · [Українська](README.uk.md)

[![CI](https://github.com/txltedxgod/telegram-store-bot/actions/workflows/ci.yml/badge.svg)](https://github.com/txltedxgod/telegram-store-bot/actions/workflows/ci.yml)

Telegram-бот інтернет-магазину на базі **aiogram 3**, **PostgreSQL**, **SQLAlchemy** та **Alembic**. Містить каталог товарів, інтерактивний кошик, оформлення замовлення через FSM, промокоди, реферальну систему та адмін-панель.

<p align="center">
  <img src="assets/catalog.gif" alt="Демо каталогу Telegram Store Bot" width="580" />
</p>

## Можливості

- Двомовний інтерфейс бота (`en` / `uk`) з вибором на старті
- Каталог товарів із категоріями та пагінацією
- Керування кошиком, промокоди та FSM-оформлення замовлень
- Реферальна програма (`/ref`) та історія замовлень
- Адмін-панель для керування товарами, розсилками та статусами замовлень

## Швидкий старт

```bash
cp .env.example .env
docker compose up --build
```

## Тести

```bash
pytest
```

## Ліцензія

[MIT](LICENSE)
