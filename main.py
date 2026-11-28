from application.commands import CreateOrderCommand, ConfirmOrderCommand
from application.handlers import OrderCommandHandler
from infrastructure.event_bus import EventBus
from domain.events import OrderCreated, OrderConfirmed

def on_order_created(event):
    if isinstance(event, OrderCreated):
        print(f"[EVENT] Order created: {event.order_id} | Amount: {event.amount}")

def on_order_confirmed(event):
    if isinstance(event, OrderConfirmed):
        print(f"[EVENT] Order confirmed: {event.order_id}")

def main():
    bus = EventBus()
    bus.subscribe(on_order_created)
    bus.subscribe(on_order_confirmed)

    handler = OrderCommandHandler(bus)

    print("=== Event-Driven Order System ===\n")

    cmd = CreateOrderCommand(order_id="ORD-001", customer_id="CUST-42", amount=299.99)
    order = handler.handle_create(cmd)
    print(f"Order status after creation: {order.status}\n")

    handler.handle_confirm(ConfirmOrderCommand(order_id="ORD-001"))
    print(f"Order status after confirmation: {order.status}")

if __name__ == "__main__":
    main()
