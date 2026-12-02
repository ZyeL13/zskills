#!/usr/bin/env bash
# Run a fastmint command with the Alchemy BSC endpoint (custom.alchemy, free
# tier) prepended to the RPC/WS pools.
#
# Resolves a fresh hsurr: surrogate on every run; the real API key is never
# in a file, an argument, or a log. Dispatches to node directly instead of
# fastmint.sh because fastmint.sh sources .env, which would overwrite these
# exports with the shipped shared QuikNode endpoint.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"
URLS="$(python3 - <<'PYEOF'
import sys
sys.path.insert(0, "/home/hatch/workspace/custom-connectors/custom.alchemy/bin")
from alchemy import endpoint_url
print(endpoint_url())
PYEOF
)"
export FASTMINT_RPCS_EXTRA="$(printf '%s\n' "$URLS" | sed -n '1p')"
# NOTE: Alchemy WSS does NOT work from this VM (handshake errors; verified
# 2026-11-11) and setting FASTMINT_WS_EXTRA emptied bench's whole newHeads
# section, so WS stays on the default publicnode/drpc pool. The HTTP(S)
# endpoint is what fastmint needs for the eth_call spin anyway.
cmd="${1:-help}"; shift || true
case "$cmd" in
  bench) exec node bench.js "$@" ;;
  recon) exec node recon.js "$@" ;;
  fire)  exec node fire.js "$@" ;;
  logs|locks) exec ./fastmint.sh "$cmd" "$@" ;;
  *) sed -n '2,8p' ./fastmint.sh ;;
esac
