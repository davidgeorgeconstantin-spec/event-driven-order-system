from domain.order import Order
from application.commands import CreateOrderCommand, ConfirmOrderCommand, CancelOrderCommand
from infrastructure.event_bus import EventBus

class OrderCommandHandler:
    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus
        self._orders = {}

    def handle_create(self, command: CreateOrderCommand) -> Order:
        order = Order(command.order_id, command.customer_id, command.amount)
        self._orders[order.order_id] = order
        self.event_bus.publish(order.pull_events())
        return order

    def handle_confirm(self, command: ConfirmOrderCommand) -> None:
        order = self._orders.get(command.order_id)
        if not order:
            raise ValueError(f"Order {command.order_id} not found")
        order.confirm()
        self.event_bus.publish(order.pull_events())

    def handle_cancel(self, command: CancelOrderCommand) -> None:
        order = self._orders.get(command.order_id)
        if not order:
            raise ValueError(f"Order {command.order_id} not found")
        order.cancel(command.reason)
        self.event_bus.publish(order.pull_events())
