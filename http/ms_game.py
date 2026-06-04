#!/usr/bin/env python3
"""Set Game mode"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if send_command("PutSurroundMode/GAME"):
        print("Surround: GAME")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
