from taskflow.storage import JsonStorage
from taskflow.logger import Logger
from taskflow.events import EventBus
from taskflow.manager import TaskManager
from taskflow.cli import CLIController

def main() -> None:
    storage = JsonStorage("data/tasks.json")
    logger = Logger("logs/taskflow.log")
    bus = EventBus()

    bus.subscribe("task_added", lambda t: logger.info("EventBus", f"Добавлена задача #{t.id}: '{t.title}'"))
    bus.subscribe("task_completed", lambda t: logger.info("EventBus", f"Выполнена задача #{t.id}"))
    bus.subscribe("task_deleted", lambda t: logger.info("EventBus", f"Удалена задача #{t.id}"))

    manager = TaskManager(storage=storage, bus=bus)
    cli = CLIController(manager=manager)
    cli.run()

if __name__ == "__main__":
    main()
