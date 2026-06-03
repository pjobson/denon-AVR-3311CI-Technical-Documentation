#!/bin/bash
# Set tuner frequency
# Usage: ./tf_set.sh <frequency>
# FM: 6 digits (087500 = 87.50 MHz)
# AM: 6 digits >050000 (105000 = 1050 kHz)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ]; then
    echo "Usage: $0 <frequency>"
    echo "FM: 6 digits (087500 = 87.50 MHz, 107900 = 107.9 MHz)"
    echo "AM: 6 digits >050000 (105000 = 1050 kHz)"
    exit 1
fi

echo -e "TFAN$1\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
