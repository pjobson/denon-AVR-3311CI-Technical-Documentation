#!/bin/bash
# Set input source
# Usage: ./si_set.sh <source>
# Sources: PHONO, CD, TUNER, DVD, BD, TV, SAT/CBL, GAME, GAME2, DOCK, V.AUX, DVR, NET/USB, etc.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ]; then
    echo "Usage: $0 <source>"
    echo "Sources: PHONO, CD, TUNER, DVD, BD, TV, SAT/CBL, GAME, GAME2, DOCK, V.AUX, DVR, NET/USB"
    echo "         RHAPSODY, NAPSTER, PANDORA, LASTFM, FLICKR, IRADIO, SERVER, FAVORITES"
    exit 1
fi

echo -e "SI$1\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
