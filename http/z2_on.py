#!/usr/bin/env python3
"""Zone 2 power on"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if send_command("PutZone_OnOff/ON", zone="zone2"):
        print("Zone 2 ON")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
