#!/usr/bin/env python3
"""Set Pure Direct mode"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if send_command("PutSurroundMode/PURE DIRECT"):
        print("Surround: PURE DIRECT")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
