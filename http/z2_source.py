#!/usr/bin/env python3
"""
Set Zone 2 input source
Usage: ./z2_source.py <source>
"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ./z2_source.py <source>")
        print("Sources: CD, DVD, BD, TV, SAT/CBL, GAME, etc.")
        sys.exit(1)

    source = sys.argv[1]
    if send_command(f"PutZone_InputFunction/{source}", zone="zone2"):
        print(f"Zone 2 Input: {source}")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
