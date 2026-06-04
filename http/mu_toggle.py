#!/usr/bin/env python3
"""Toggle mute"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import get_status, send_command

if __name__ == "__main__":
    status = get_status()
    current_mute = status.get('mute', 'off')

    if current_mute.lower() == 'on':
        if send_command("PutVolumeMute/off"):
            print("Mute OFF")
        else:
            print("Failed", file=sys.stderr)
            sys.exit(1)
    else:
        if send_command("PutVolumeMute/on"):
            print("Mute ON")
        else:
            print("Failed", file=sys.stderr)
            sys.exit(1)
