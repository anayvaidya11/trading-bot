# Thin wrapper around the Anthropic Python SDK.
# Sends assembled prompts to Claude and returns the markdown response text.
# Uses prompt caching (cache_control headers) so repeated system prompts
# don't count toward token costs on every daily run.
