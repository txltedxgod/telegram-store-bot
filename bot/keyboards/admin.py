"""Inline keyboards for the admin panel."""
from __future__ import annotations

from aiogram.enums import ButtonStyle
from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot.database.models import Category, Order, OrderStatus, Product
from bot.keyboards.callbacks import AdminCB
from bot.utils.texts import money


def _plain_status(status: OrderStatus) -> str:
    return {
        OrderStatus.pending: "Pending",
        OrderStatus.paid: "Paid",
        OrderStatus.completed: "Completed",
        OrderStatus.cancelled: "Cancelled",
    }.get(status, status.value)


def admin_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="+ Add product", callback_data=AdminCB(action="add"), style=ButtonStyle.SUCCESS)
    kb.button(text="Edit product", callback_data=AdminCB(action="edit"), style=ButtonStyle.PRIMARY)
    kb.button(text="Delete product", callback_data=AdminCB(action="delete"), style=ButtonStyle.DANGER)
    kb.button(text="Orders", callback_data=AdminCB(action="orders"))
    kb.button(text="Stats", callback_data=AdminCB(action="stats"))
    kb.button(text="Broadcast", callback_data=AdminCB(action="broadcast"))
    kb.button(text="Promocodes", callback_data=AdminCB(action="promo"))
    kb.button(text="Top products", callback_data=AdminCB(action="top"))
    kb.button(text="Export CSV", callback_data=AdminCB(action="export"))
    kb.adjust(2, 2, 2, 2, 1)
    return kb.as_markup()


def back_admin() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="« Admin menu", callback_data=AdminCB(action="menu"))
    return kb.as_markup()


def categories_pick_kb(categories: list[Category]) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    for category in categories:
        kb.button(
            text=category.title,
            callback_data=AdminCB(action="pickcat", item_id=category.id),
        )
    kb.adjust(1)
    return kb.as_markup()


def products_pick_kb(products: list[Product], action: str) -> InlineKeyboardMarkup:
    """action = 'del' or 'editpick'."""
    kb = InlineKeyboardBuilder()
    for product in products:
        kb.button(
            text=f"{product.name} ({money(product.price)}, stock: {product.stock})",
            callback_data=AdminCB(action=action, item_id=product.id),
            style=ButtonStyle.DANGER if action == "del" else None,
        )
    kb.button(text="« Admin menu", callback_data=AdminCB(action="menu"))
    kb.adjust(1)
    return kb.as_markup()


def edit_field_kb(product_id: int) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Name", callback_data=AdminCB(action="editfield", item_id=product_id, value="name"))
    kb.button(text="Price", callback_data=AdminCB(action="editfield", item_id=product_id, value="price"))
    kb.button(text="Description", callback_data=AdminCB(action="editfield", item_id=product_id, value="description"))
    kb.button(text="Stock", callback_data=AdminCB(action="editfield", item_id=product_id, value="stock"))
    kb.button(text="« Admin menu", callback_data=AdminCB(action="menu"))
    kb.adjust(2, 2, 1)
    return kb.as_markup()


def admin_order_kb(order: Order) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    for status in OrderStatus:
        if status == order.status:
            continue
        kb.button(
            text=f"-> {_plain_status(status)}",
            callback_data=AdminCB(action="setstatus", item_id=order.id, value=status.value),
            style=(
                ButtonStyle.DANGER
                if status == OrderStatus.cancelled
                else ButtonStyle.SUCCESS
                if status in (OrderStatus.paid, OrderStatus.completed)
                else None
            ),
        )
    kb.button(text="« Orders", callback_data=AdminCB(action="orders"))
    kb.adjust(1)
    return kb.as_markup()


def admin_orders_kb(orders: list[Order]) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    for order in orders:
        kb.button(
            text=f"#{order.id} — {money(order.total_price)} — {_plain_status(order.status)}",
            callback_data=AdminCB(action="order", item_id=order.id),
        )
    kb.button(text="« Admin menu", callback_data=AdminCB(action="menu"))
    kb.adjust(1)
    return kb.as_markup()


def broadcast_confirm_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Send to all", callback_data=AdminCB(action="bcast_send"), style=ButtonStyle.PRIMARY)
    kb.button(text="Cancel", callback_data=AdminCB(action="menu"))
    kb.adjust(2)
    return kb.as_markup()
