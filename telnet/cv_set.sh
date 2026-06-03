#!/bin/bash
# Set channel volume
# Usage: ./cv_set.sh <channel> <level|UP|DOWN>
# Channels: FL, FR, C, SW, SL, SR, SBL, SBR, FHL, FHR
# Level: 38-62 (50=0dB), or UP/DOWN
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ] || [ -z "$2" ]; then
    echo "Usage: $0 <channel> <level|UP|DOWN>"
    echo "Channels: FL, FR, C, SW, SL, SR, SBL, SBR, FHL, FHR"
    echo "Level: 38-62 (38=-12dB, 50=0dB, 62=+12dB), or UP/DOWN"
    exit 1
fi

echo -e "CV$1 $2\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
