#!/bin/bash
# Set resolution to Auto
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"
echo -e "VSSCAUTO\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
