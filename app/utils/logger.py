import logging

logger = logging.getLogger("app_logger")
logger.setLevel(logging.INFO)

console = logging.StreamHandler()
formatter = logging.Formatter("[%(asctime)s] %(levelname)s in %(module)s: %(message)s")
console.setFormatter(formatter)
logger.addHandler(console)
