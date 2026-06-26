import argparse
import logging
from pythonjsonlogger import jsonlogger


def configure_logger() -> logging.Logger:
    logger = logging.getLogger("platform-automation")
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    formatter = jsonlogger.JsonFormatter("%(asctime)s %(name)s %(levelname)s %(message)s")
    handler.setFormatter(formatter)
    logger.handlers = [handler]
    return logger


def run_health_check(cluster: str) -> int:
    logger = configure_logger()
    logger.info("running health check", extra={"cluster": cluster})
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Kubernetes health checks")
    parser.add_argument("--cluster", required=True)
    args = parser.parse_args()
    raise SystemExit(run_health_check(args.cluster))


if __name__ == "__main__":
    main()
