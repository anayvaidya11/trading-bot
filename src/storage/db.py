# Manages a local SQLite database (path set in settings.yaml) to cache raw API
# responses and record which tickers have already been fetched today.
# Prevents redundant API calls if the script is re-run on the same day.
