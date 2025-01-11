# Search My Discord Backend

A Discord bot integrated with Meilisearch for message indexing and searching.

## Features

- Index Discord messages into Meilisearch.
- Search messages via Meilisearch Search Preview (intended for development only).
- Meilisearch Admin UI
- View recent logs and monitor bot activity.

## Requirements

- Python 3.12+
- Docker
- Discord Bot Token (with `Message Content Intent` Enabled)

## Setup

1. Clone the repository.
2. Add your environment variables in `.env` file.
   - `DISCORD_TOKEN`
   - `MEILISEARCH_MASTER_KEY`
   - `SEARCH_URL` (Optional)
   - `LOG_LEVEL` (Optional)
3. Build and start the containers using `docker compose up --build`.
4. Access the Meilisearch Admin UI at http://localhost:24900:
   - Set the Host to `http://localhost:7700` and the API Key to `{MEILISEARCH_MASTER_KEY}`.
5. Set up the `Search My Discord Frontent`, or connect your own

## Limitations

The bot does not crawl the old history. Collects messages by realtime events only.

## Development

Use the provided `devcontainer` for consistent development environments.

- Run `source run.sh` to start the indexing bot inside the devcontainer.
- Access `Search Preview` at http://localhost:7700.
