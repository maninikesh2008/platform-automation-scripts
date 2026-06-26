import argparse
import logging
from pythonjsonlogger import jsonlogger


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    handler.setFormatter(jsonlogger.JsonFormatter("%(asctime)s %(name)s %(levelname)s %(message)s"))
    logger.handlers = [handler]
    return logger


def main() -> None:
    parser = argparse.ArgumentParser(description="Platform automation utility")
    parser.add_argument("--mode", required=True, choices=["github", "logs", "incident", "cost"])
    args = parser.parse_args()
    logger = get_logger("platform-utility")
    logger.info("running mode", extra={"mode": args.mode})


if __name__ == "__main__":
    main()
