import os

from dotenv import load_dotenv

load_dotenv()

LOG_LEVEL: str = os.getenv("LOG_LEVEL", "").upper() or "INFO"
DISCORD_TOKEN: str = os.getenv("DISCORD_TOKEN", "")
MEILISEARCH_HOST: str = os.getenv("MEILISEARCH_HOST", "http://meilisearch:7700")
MEILISEARCH_MASTER_KEY: str = os.getenv("MEILISEARCH_MASTER_KEY", "")
SEARCH_URL: str = os.getenv("SEARCH_URL", "")
