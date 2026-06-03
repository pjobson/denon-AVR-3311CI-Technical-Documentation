#!/bin/bash
# Query sleep timer
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"
echo -e "SLP?\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
