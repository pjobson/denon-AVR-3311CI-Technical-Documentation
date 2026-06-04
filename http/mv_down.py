#!/usr/bin/env python3
"""Volume down (0.5 dB)"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if send_command("PutMasterVolumeBtn/<"):
        print("Volume DOWN")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
