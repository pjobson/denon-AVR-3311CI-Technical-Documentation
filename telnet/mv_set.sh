#!/bin/bash
# Set master volume
# Usage: ./mv_set.sh <level>
# Level: 00-99 (00=min, 99=max), or 3-digit for half-dB (e.g., 505 = 50.5)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ]; then
    echo "Usage: $0 <level>"
    echo "Level: 00-99 (00=min, 99=max)"
    echo "Example: $0 50"
    exit 1
fi

echo -e "MV$1\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
