# Entry point — run this file to generate the daily research brief.
# Loads the watchlist and settings, runs all ingestion modules in sequence,
# sends the collected data to Claude, and saves the brief to data/reports/.
# Intended to be triggered once a day via cron or a scheduler like APScheduler.
