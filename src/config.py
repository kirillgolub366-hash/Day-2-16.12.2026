APP_NAME = "TaskFlow"
APP_VERSION = "0.1.0"
DEFAULT_STORAGE_PATH = "tasks.json"
MAX_TITLE_LENGTH = 100

def get_banner() -> str:
    return f"=== {APP_NAME} v{APP_VERSION} (Python) ==="
