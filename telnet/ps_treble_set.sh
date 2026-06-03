#!/bin/bash
# Set treble level
# Usage: ./ps_treble_set.sh <level>
# Level: 44-56 (44=-6dB, 50=0dB, 56=+6dB)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ]; then
    echo "Usage: $0 <level>"
    echo "Level: 44-56 (44=-6dB, 50=0dB, 56=+6dB)"
    exit 1
fi

echo -e "PSTRE $1\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
