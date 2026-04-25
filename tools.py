import logging
import os
import yaml
from logging.handlers import TimedRotatingFileHandler

from config import PATH


def read_yaml(file_name):
    """Read a YAML data file from data/ and return a list for pytest parametrize."""
    file_path = os.path.join(PATH, "data", file_name)
    with open(file_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    return data if isinstance(data, list) else [data]


class GetLog:
    __log = None

    @classmethod
    def get_log(cls):
        if cls.__log is None:
            logger = logging.getLogger("api_test")
            logger.setLevel(logging.INFO)
            logger.propagate = False

            if not logger.handlers:
                log_dir = os.path.join(PATH, "log")
                os.makedirs(log_dir, exist_ok=True)
                log_file = os.path.join(log_dir, "api.log")
                fmt = logging.Formatter(
                    "%(asctime)s %(levelname)s [%(filename)s:%(lineno)d] - %(message)s"
                )

                file_handler = TimedRotatingFileHandler(
                    filename=log_file,
                    when="midnight",
                    interval=1,
                    backupCount=3,
                    encoding="utf-8",
                )
                file_handler.setFormatter(fmt)
                logger.addHandler(file_handler)

            cls.__log = logger
        return cls.__log


log = GetLog.get_log()

