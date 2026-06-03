#!/bin/bash
# Set Zone 2 volume
# Usage: ./z2_vol_set.sh <level>
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ]; then
    echo "Usage: $0 <level>"
    echo "Level: 00-99"
    exit 1
fi

echo -e "Z2$1\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
