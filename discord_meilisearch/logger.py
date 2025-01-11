import logging
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path

from discord_meilisearch.environment_variables import LOG_LEVEL

log_directory: Path = Path("logs")

log_directory.mkdir(parents=True, exist_ok=True)
log_handler = TimedRotatingFileHandler(
    log_directory / "bot.log",
    when="midnight",
    utc=True,
    backupCount=31,
)

log_level = getattr(logging, LOG_LEVEL)
logging.basicConfig(
    handlers=[log_handler],
    level=log_level,
    format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
)

logger = logging.getLogger("discord_meilisearch")
