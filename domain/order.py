from typing import List
from domain.events import DomainEvent, OrderCreated, OrderConfirmed, OrderCancelled

class Order:
    def __init__(self, order_id: str, customer_id: str, amount: float):
        if amount <= 0:
            raise ValueError("Order amount must be positive")
        self.order_id = order_id
        self.customer_id = customer_id
        self.amount = amount
        self.status = "pending"
        self._events: List[DomainEvent] = []
        self._record(OrderCreated(order_id=order_id, customer_id=customer_id, amount=amount))

    def confirm(self) -> None:
        if self.status != "pending":
            raise ValueError(f"Cannot confirm order in status '{self.status}'")
        self.status = "confirmed"
        self._record(OrderConfirmed(order_id=self.order_id))

    def cancel(self, reason: str) -> None:
        if self.status == "cancelled":
            raise ValueError("Order already cancelled")
        if self.status == "confirmed":
            raise ValueError("Confirmed orders cannot be cancelled directly")
        self.status = "cancelled"
        self._record(OrderCancelled(order_id=self.order_id, reason=reason))

    def _record(self, event: DomainEvent) -> None:
        self._events.append(event)

    def pull_events(self) -> List[DomainEvent]:
        events = self._events[:]
        self._events.clear()
        return events
