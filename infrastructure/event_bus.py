from typing import List, Callable
from domain.events import DomainEvent

class EventBus:
    def __init__(self):
        self._handlers: List[Callable] = []

    def subscribe(self, handler: Callable) -> None:
        self._handlers.append(handler)

    def publish(self, events: List[DomainEvent]) -> None:
        for event in events:
            for handler in self._handlers:
                handler(event)
