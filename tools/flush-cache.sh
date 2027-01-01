#!/bin/bash
# Clears the Cloudflare cache. The token is added by the environment's network secret; none is stored here.
# Clear W3 Total Cache first (w3tc_flush_all through a temporary snippet).
curl -s -m 30 -X POST https://api.cloudflare.com/client/v4/zones/fef8fcb3e73448adfe8f21fe20a17a65/purge_cache -H 'Content-Type: application/json' --data '{"purge_everything":true}' | grep -o '"success":[a-z]*'
