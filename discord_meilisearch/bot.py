import asyncio

from discord import Intents, Interaction, Message
from discord.ext import commands

from discord_meilisearch.environment_variables import SEARCH_URL
from discord_meilisearch.logger import log_directory, logger
from discord_meilisearch.meili_client import (
    index_message,
    setup_meilisearch,
    update_indexed_message,
)
from discord_meilisearch.safe_message import MAX_LENGTH, send_safe_message

intents: Intents = Intents.default()
intents.messages = True
intents.message_content = True
bot = commands.Bot(command_prefix="/", intents=intents)


async def sync_slash_commands() -> None:
    """Synchronizes the bot's slash commands with the Discord API."""
    try:
        await bot.tree.sync()
        logger.info("Slash commands synced successfully.")
    except Exception:
        logger.exception("Failed to sync slash commands.")


@bot.event
async def on_ready() -> None:
    """Handles the bot's readiness event."""
    logger.info("Bot connected as %s", bot.user)
    coroutines = (
        setup_meilisearch(),
        sync_slash_commands(),
    )
    await asyncio.gather(*coroutines, return_exceptions=True)


@bot.event
async def on_message(message: Message) -> None:
    """Handles new messages, including messages in threads."""
    if message.author.bot:
        return
    await index_message(message)


@bot.event
async def on_message_edit(_before: Message, after: Message) -> None:
    """Handles message edits, including messages in threads."""
    if after.author.bot:
        return
    await update_indexed_message(after)


@bot.tree.command(name="search")
async def search(interaction: Interaction) -> None:
    """Provides the search url."""
    if SEARCH_URL:
        await send_safe_message(interaction, f"Search URL: {SEARCH_URL}")
    else:
        await send_safe_message(interaction, "Search URL is not configured.")


@bot.tree.command(name="logs")
async def logs(interaction: Interaction) -> None:
    """Fetches recent logs."""
    try:
        with (log_directory / "bot.log").open() as log_file:
            log_data: str = log_file.read()[-MAX_LENGTH:]
        await send_safe_message(interaction, log_data, "Recent Logs:\n```{}```")
    except Exception:
        logger.exception("Error fetching logs.")
        await send_safe_message(interaction, "Error fetching logs.")
