#!/bin/bash
# Denon AVR Telnet Command Sender
# Usage: ./denon_send.sh "COMMAND"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/denon.conf"

if [ -z "$1" ]; then
    echo "Usage: $0 <command>"
    echo "Example: $0 PW?"
    exit 1
fi

COMMAND="$1"

# Send command and capture response
RESPONSE=$(echo -e "${COMMAND}\r" | nc -w "$DENON_TIMEOUT" "$DENON_IP" "$DENON_PORT" 2>/dev/null)

if [ $? -eq 0 ] && [ -n "$RESPONSE" ]; then
    echo "$RESPONSE"
else
    echo "No response or connection failed"
    exit 1
fi
