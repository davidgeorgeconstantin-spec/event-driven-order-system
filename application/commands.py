from dataclasses import dataclass

@dataclass
class CreateOrderCommand:
    order_id: str
    customer_id: str
    amount: float

@dataclass
class ConfirmOrderCommand:
    order_id: str

@dataclass
class CancelOrderCommand:
    order_id: str
    reason: str
