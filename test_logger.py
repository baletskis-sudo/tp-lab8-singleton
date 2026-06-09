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
    assert logger1 is logger2

def test_logging_writes_to_file(fresh_logger):
    test_msg = "Тестовое сообщение"
    fresh_logger.log(test_msg, "ERROR")
    with open("app.log", "r", encoding="utf-8") as f:
        content = f.read()
    assert "[ERROR] Тестовое сообщение" in content

def test_log_file_created_after_log(fresh_logger):
    import os
    assert not os.path.exists("app.log")
    fresh_logger.log("Первое сообщение")
    assert os.path.exists("app.log")

def test_clear_log_removes_content(fresh_logger):
    fresh_logger.log("Сообщение1")
    fresh_logger.log("Сообщение2")
    with open("app.log", "r") as f:
        before = len(f.read())
    fresh_logger.clear_log()
    with open("app.log", "r") as f:
        after = len(f.read())
    assert after == 0
    assert before > 0

def test_instances_share_state():
    logger1 = ApplicationLogger()
    logger2 = ApplicationLogger()
    assert logger1.log_file == logger2.log_file
    logger1.log_file = "changed.log"
    assert logger2.log_file == "changed.log"