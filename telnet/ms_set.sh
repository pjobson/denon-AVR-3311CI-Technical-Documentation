#!/bin/bash
# Set surround mode
# Usage: ./ms_set.sh <mode>
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ]; then
    echo "Usage: $0 <mode>"
    echo "Modes: DIRECT, PURE DIRECT, STEREO, STANDARD, DOLBY DIGITAL, DTS SURROUND"
    echo "       MCH STEREO, ROCK ARENA, JAZZ CLUB, MONO MOVIE, MATRIX, VIDEO GAME, VIRTUAL"
    exit 1
fi

echo -e "MS$*\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
