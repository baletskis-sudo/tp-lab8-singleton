# logger.py
import os

class ApplicationLogger:
    """
    Паттерн Одиночка для системного логгера.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if not self._initialized:
            self.log_file = "app.log"
            self._initialized = True

    def log(self, message: str, level: str = "INFO"):
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(f"[{level}] {message}\n")
        print(f"[{level}] {message}")

    def clear_log(self):
        """Удаляет файл лога, если он существует."""
        if os.path.exists(self.log_file):
            os.remove(self.log_file)