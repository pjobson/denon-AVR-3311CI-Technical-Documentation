#!/usr/bin/env python3
"""Zone 2 mute off"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if send_command("PutVolumeMute/off", zone="zone2"):
        print("Zone 2 Mute OFF")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
