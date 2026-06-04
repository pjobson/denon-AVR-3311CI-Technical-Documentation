#!/usr/bin/env python3
"""
Set master volume
Usage: ./mv_set.py <level>
Level: -80.0 to 18.0 (in dB)
"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ./mv_set.py <level>")
        print("Level: -80.0 to 18.0 (in dB)")
        print("Example: ./mv_set.py -30.0")
        sys.exit(1)

    level = sys.argv[1]
    if send_command(f"PutMasterVolumeSet/{level}"):
        print(f"Volume set to {level} dB")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
