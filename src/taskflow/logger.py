from datetime import datetime
from pathlib import Path

class Logger:
    def __init__(self, log_path: str = "logs/taskflow.log") -> None:
        self.path = Path(log_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def log(self, level: str, module: str, message: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{timestamp}] [{level}] [{module}] {message}\n"
        with self.path.open("a", encoding="utf-8") as f:
            f.write(line)

    def info(self, module: str, message: str) -> None:
        self.log("INFO", module, message)

    def warning(self, module: str, message: str) -> None:
        self.log("WARNING", module, message)

    def error(self, module: str, message: str) -> None:
        self.log("ERROR", module, message)
