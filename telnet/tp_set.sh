#!/bin/bash
# Set tuner preset
# Usage: ./tp_set.sh <preset>
# Presets: A1-A8, B1-B8, C1-C8, etc.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ]; then
    echo "Usage: $0 <preset>"
    echo "Presets: A1-A8, B1-B8, C1-C8, etc."
    exit 1
fi

echo -e "TPAN$1\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
