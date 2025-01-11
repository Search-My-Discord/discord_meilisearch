from discord_meilisearch.bot import bot
from discord_meilisearch.environment_variables import DISCORD_TOKEN


def main() -> None:
    """Runs the bot."""
    bot.run(DISCORD_TOKEN, root_logger=True)
