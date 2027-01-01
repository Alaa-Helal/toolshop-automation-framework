import logging
import os


def get_logger(name: str = "toolshop") -> logging.Logger:
    worker_id = os.environ.get("PYTEST_XDIST_WORKER", "master")
    os.makedirs("logs", exist_ok=True)
    log_file = os.path.join("logs", f"test_{worker_id}.log")

    logger = logging.getLogger(f"{name}_{worker_id}")
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    logger.propagate = False
    return logger
