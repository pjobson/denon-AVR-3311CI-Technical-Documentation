#!/usr/bin/env python3
"""Zone 2 volume down"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if send_command("PutMasterVolumeBtn/<", zone="zone2"):
        print("Zone 2 Volume DOWN")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
