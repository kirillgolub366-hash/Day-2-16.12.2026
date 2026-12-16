from typing import Any, Callable, Dict, List

EventHandler = Callable[[Any], None]

class EventBus:
    def __init__(self) -> None:
        self._subscribers: Dict[str, List[EventHandler]] = {}

    def subscribe(self, event_name: str, handler: EventHandler) -> None:
        self._subscribers.setdefault(event_name, []).append(handler)

    def emit(self, event_name: str, payload: Any = None) -> None:
        for handler in self._subscribers.get(event_name, []):
            handler(payload)
