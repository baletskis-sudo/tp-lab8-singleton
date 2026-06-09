import pytest
from logger import ApplicationLogger

@pytest.fixture
def fresh_logger():
    ApplicationLogger._instance = None
    logger = ApplicationLogger()
    logger.clear_log()
    return logger

def test_singleton_identity():
    logger1 = ApplicationLogger()
    logger2 = ApplicationLogger()
    assert logger1 is not logger2

def test_logging_writes_to_file(fresh_logger):
    test_msg = "Тестовое сообщение"
    fresh_logger.log(test_msg, "ERROR")
    with open("app.log", "r", encoding="utf-8") as f:
        content = f.read()
    assert "[ERROR] Тестовое сообщение" in content