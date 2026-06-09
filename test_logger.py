# test_logger.py
import pytest
import os
from logger import ApplicationLogger

@pytest.fixture
def fresh_logger():
    """Сбрасывает синглтон и удаляет файл лога перед тестом."""
    ApplicationLogger._instance = None
    logger = ApplicationLogger()
    logger.clear_log()   # теперь удаляет файл, если он есть
    return logger

# === ТЕСТ 1: проверка одиночки ===
def test_singleton_identity():
    logger1 = ApplicationLogger()
    logger2 = ApplicationLogger()
    assert logger1 is logger2
    assert id(logger1) == id(logger2)

# === ТЕСТ 2: запись в файл ===
def test_logging_writes_to_file(fresh_logger):
    test_msg = "Тестовое сообщение"
    fresh_logger.log(test_msg, "ERROR")
    with open("app.log", "r", encoding="utf-8") as f:
        content = f.read()
    assert "[ERROR] Тестовое сообщение" in content
    assert test_msg in content

# === ТЕСТ 3: файл создаётся только после записи ===
def test_log_file_created_after_log(fresh_logger):
    # После clear_log файла нет
    assert not os.path.exists("app.log")
    # Пишем сообщение
    fresh_logger.log("Первое сообщение")
    # Файл должен появиться
    assert os.path.exists("app.log")
    # И он не пустой
    assert os.path.getsize("app.log") > 0

# === ТЕСТ 4: clear_log действительно удаляет файл ===
def test_clear_log_removes_file(fresh_logger):
    # Сначала пишем несколько сообщений
    fresh_logger.log("Сообщение1")
    fresh_logger.log("Сообщение2")
    assert os.path.exists("app.log")
    # Очищаем
    fresh_logger.clear_log()
    # Файл должен исчезнуть
    assert not os.path.exists("app.log")

# === ТЕСТ 5: все экземпляры разделяют состояние (log_file) ===
def test_instances_share_state():
    logger1 = ApplicationLogger()
    logger2 = ApplicationLogger()
    # Изначально log_file одинаковый
    assert logger1.log_file == logger2.log_file == "app.log"
    # Меняем у первого
    logger1.log_file = "changed.log"
    # У второго тоже изменилось
    assert logger2.log_file == "changed.log"