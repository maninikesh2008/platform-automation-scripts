import argparse
import logging
from pythonjsonlogger import jsonlogger


def configure_logger() -> logging.Logger:
    logger = logging.getLogger("aws-inventory")
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    handler.setFormatter(jsonlogger.JsonFormatter("%(asctime)s %(name)s %(levelname)s %(message)s"))
    logger.handlers = [handler]
    return logger


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect AWS inventory")
    parser.add_argument("--region", required=True)
    args = parser.parse_args()
    logger = configure_logger()
    logger.info("collecting inventory", extra={"region": args.region})


if __name__ == "__main__":
    main()
