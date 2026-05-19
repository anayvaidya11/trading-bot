# Trading Research Bot

A daily research brief generator for a watchlist of 10 stocks.
Every morning it pulls prices, news, and SEC filings, sends them to Claude,
and writes a Markdown research report — no automated trading involved.

## Quickstart

```bash
# 1. Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Create a virtual environment and install dependencies
uv sync

# 3. Copy the env template and add your API keys
cp .env.example .env
# then open .env and fill in ANTHROPIC_API_KEY

# 4. Edit your watchlist
#    config/watchlist.yaml — change the 10 tickers to whatever you want

# 5. Run it
uv run python src/main.py
```

Reports are saved to `data/reports/YYYY-MM-DD.md`.

## Project layout

```
config/          — watchlist and settings (edit these)
src/ingestion/   — modules that fetch data from the internet
src/research/    — Claude prompt logic and API client
src/reports/     — Markdown report assembly
src/storage/     — SQLite cache so we don't re-fetch the same data
data/reports/    — generated daily briefs (committed)
data/raw/        — raw API responses (gitignored)
tests/           — unit tests
```

## Adding a dependency

```bash
uv add <package-name>
```

## Running tests

```bash
uv run pytest
```
