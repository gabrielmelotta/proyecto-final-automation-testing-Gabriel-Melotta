import logging
from utils.config import LOG_FILE
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

logger = logging.getLogger("test_logger")
logger.setLevel(logging.INFO)

if not logger.handlers:
    fh = logging.FileHandler(LOG_FILE, mode="w", encoding="utf-8")
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    fh.setFormatter(formatter)
    logger.addHandler(fh)
