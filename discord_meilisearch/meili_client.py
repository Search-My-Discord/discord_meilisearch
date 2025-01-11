import asyncio
import time

from discord import Message
from meilisearch import Client

from discord_meilisearch.environment_variables import (
    MEILISEARCH_HOST,
    MEILISEARCH_MASTER_KEY,
)
from discord_meilisearch.logger import logger

meili_client = Client(MEILISEARCH_HOST, MEILISEARCH_MASTER_KEY)
index_name: str = "discord_messages"
index = meili_client.index(index_name)


async def setup_meilisearch() -> None:
    """Sets up the Meilisearch index asynchronously."""
    logger.info("Starting Meilisearch index setup.")
    start_time: float = time.time()
    try:
        await asyncio.to_thread(
            meili_client.create_index,
            index_name,
            {"primaryKey": "id"},
        )
        await asyncio.to_thread(
            index.update_settings,
            {
                "sortableAttributes": [
                    "timestamp",
                ],
                "filterableAttributes": [
                    "author_id",
                    "author",
                    "guild_id",
                    "guild_name",
                    "channel_id",
                    "channel_name",
                    "channel_type",
                    "parent_id",
                    "parent_name",
                    "timestamp",
                ],
                "rankingRules": [
                    "words",
                    "typo",
                    "proximity",
                    "attribute",
                    "sort",
                    "exactness",
                    "timestamp:desc",
                ],
            },
        )
        logger.info("Index '%s' created successfully.", index_name)
    except Exception:
        logger.exception("Index '%s' already exists or setup failed.", index_name)
    finally:
        elapsed_time: float = time.time() - start_time
        logger.info("Finished Meilisearch index setup in %.2f seconds.", elapsed_time)


async def index_message(message: Message) -> None:
    """Indexes a Discord message into Meilisearch."""
    if message.guild is None or not message.content:
        return
    try:
        document = build_document(message)
        await asyncio.to_thread(index.add_documents, [document])
        logger.info(
            "Indexed message: %s (Guild: %s, Channel: %s)",
            message.id,
            message.guild.name,
            str(message.channel.name),  # type: ignore  # noqa: PGH003
        )
    except Exception:
        logger.exception("Failed to index message %d.", message.id)


async def update_indexed_message(message: Message) -> None:
    """Updates an indexed Discord message in Meilisearch."""
    if message.guild is None or not message.content:
        return
    try:
        document = build_document(message)
        await asyncio.to_thread(index.update_documents, [document])
        logger.info(
            "Updated indexed message: %s (Guild: %s, Channel: %s)",
            message.id,
            message.guild.name,
            str(message.channel.name),  # type: ignore  # noqa: PGH003
        )
    except Exception:
        logger.exception("Failed to update message %d.", message.id)


def build_document(message: Message) -> dict[str, str | int | None]:
    """Builds a document dictionary from a Discord message."""
    if message.guild is None:
        raise ValueError(message)
    channel_name = message.channel.name  # type: ignore  # noqa: PGH003
    parent_id, parent_name = None, None
    thread = message.thread
    if thread:
        parent_id = thread.parent_id
        parent = thread.parent
        parent_name = None if parent is None else str(parent)
    return {
        "id": message.id,
        "author_id": message.author.id,
        "author": str(message.author),
        "content": message.content,
        "guild_id": message.guild.id,
        "guild_name": message.guild.name,
        "channel_id": message.channel.id,
        "channel_name": None if channel_name is None else str(channel_name),  # type: ignore  # noqa: PGH003
        "channel_type": message.channel.__class__.__name__,
        "parent_id": parent_id,
        "parent_name": parent_name,
        "created_at": message.created_at.isoformat(),
        "edited_at": None
        if message.edited_at is None
        else message.edited_at.isoformat(),
        "timestamp": int(message.created_at.timestamp() * 1000),
        "jump_url": message.jump_url,
    }
