#!/bin/bash
# Power standby
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"
echo -e "PWSTANDBY\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null
