"""Логирование Voice2Text: консоль + файл в профиле пользователя."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

LOG_DIR = Path.home() / ".voice2text"
LOG_FILE = LOG_DIR / "voice2text.log"


def setup_logging() -> logging.Logger:
    """Настроить логгер один раз на процесс."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    root = logging.getLogger("voice2text")
    if root.handlers:
        return root

    root.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")

    console = logging.StreamHandler(sys.stdout)
    console.setFormatter(formatter)
    root.addHandler(console)

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)
    root.addHandler(file_handler)

    return root


def get_log_path() -> Path:
    return LOG_FILE
