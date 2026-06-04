#!/usr/bin/env python3
"""Set DTS Surround mode"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if send_command("PutSurroundMode/DTS SURROUND"):
        print("Surround: DTS SURROUND")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
