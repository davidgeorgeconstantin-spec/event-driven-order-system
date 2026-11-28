# Event-Driven Order System

Senior-level implementation of an event-driven order processing system using Domain-Driven Design principles, CQRS, and domain events.

## Architecture Highlights

- **Domain-Driven Design** — Rich domain model with encapsulated business rules
- **CQRS** — Separation of command and query responsibilities
- **Domain Events** — Decoupled side effects through event publishing
- **Resilience** — Idempotent handlers and explicit error boundaries
- **Testability** — Pure domain logic isolated from infrastructure

## Project Structure

```
event-driven-order-system/
├── domain/
│   ├── events.py
│   └── order.py
├── application/
│   ├── commands.py
│   └── handlers.py
├── infrastructure/
│   └── event_bus.py
├── main.py
└── requirements.txt
```

## Skills Demonstrated

- Advanced domain modeling
- Event-driven architecture
- Separation of concerns at scale
- Explicit state transitions
- Infrastructure abstraction

## Run
```bash
pip install -r requirements.txt
python main.py
```
