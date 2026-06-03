#!/bin/bash
# Set Zone 2 input source
# Usage: ./z2_source.sh <source>
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ]; then
    echo "Usage: $0 <source>"
    echo "Sources: CD, DVD, BD, TV, SAT/CBL, GAME, etc."
    exit 1
fi

echo -e "Z2$1\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
