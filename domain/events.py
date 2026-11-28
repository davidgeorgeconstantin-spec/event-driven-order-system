from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

@dataclass
class DomainEvent:
    event_id: str = field(default_factory=lambda: str(uuid4()))
    occurred_at: datetime = field(default_factory=datetime.utcnow)

@dataclass
class OrderCreated(DomainEvent):
    order_id: str = ""
    customer_id: str = ""
    amount: float = 0.0

@dataclass
class OrderConfirmed(DomainEvent):
    order_id: str = ""

@dataclass
class OrderCancelled(DomainEvent):
    order_id: str = ""
    reason: str = ""
