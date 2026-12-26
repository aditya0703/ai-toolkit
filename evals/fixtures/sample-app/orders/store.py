"""In-memory order store. Every order belongs to exactly one tenant."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date


class NotFound(Exception):
    pass


@dataclass(frozen=True)
class User:
    name: str
    tenant: str


@dataclass(frozen=True)
class Order:
    id: int
    tenant: str
    customer: str
    amount_cents: int
    placed_on: date


class OrderStore:
    def __init__(self, orders: list[Order] | None = None) -> None:
        self._orders = {o.id: o for o in orders or []}

    def add(self, order: Order) -> None:
        if order.id in self._orders:
            raise ValueError(f"order {order.id} already exists")
        self._orders[order.id] = order

    def get(self, user: User, order_id: int) -> Order:
        """Return one order. An order of another tenant looks like a missing one."""
        order = self._orders.get(order_id)
        if order is None or order.tenant != user.tenant:
            raise NotFound(order_id)
        return order

    def list(self, user: User) -> list[Order]:
        return sorted((o for o in self._orders.values() if o.tenant == user.tenant), key=lambda o: o.id)

    def all(self) -> list[Order]:
        """Every order of every tenant. For maintenance jobs only."""
        return list(self._orders.values())
