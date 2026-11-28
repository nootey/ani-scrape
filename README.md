# ani-scrape

A lightweight anime and manga release tracker that monitors AniList and sends Discord notifications when new episodes or chapters are released for your subscribed series.

## Features

- AniList Sync - Automatically sync your WATCHING/READING lists from AniList
- Search & subscribe - Search AniList's database and subscribe to any anime or manga
- Automatic notifications - Get Discord notifications when new episodes/chapters are released
- Lightweight local storage for your subscriptions
- Interactive command-line interface for managing subscriptions

## Configuration

You need a `.env` file in the project root. Local runs and Docker both read it.
Copy `.env.example` to `.env`, then add your Discord webhook and AniList username.
The other values have reasonable defaults.

To get a notification when a scrape fails, set `DISCORD_NOTIFY_ON_ERROR=true`.

### How to access Discords webhook URL

- You need access to a Discord server where you are at least admin or higher.
- The Webhook URL can be generated via settings:
  - `Server settings -> Integrations -> Webhooks -> New Webhook`
- Select a channel and name the hook.
- Once you get the URL, paste it in your `.env` as `DISCORD_WEBHOOK_URL`

## Docker

You can run the app locally, but the easiest way is with Docker.
Run the scrapper with this command:

```bash
make docker-up
```

This pulls the published `nootey/aniscrape` image for amd64 and arm64, so the same command also updates the app.
To build from source instead, use `make docker-up build=1`.

**Manual Mode**
```bash
docker exec -it aniscrape python main.py --manual
```

## Local
If you want to run ani-scrape locally for development:

```bash
uv sync
```

Run the app
```bash
python -m main
```
