#!/usr/bin/env python3
"""Select NET/USB input"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if send_command("PutZone_InputFunction/NET/USB"):
        print("Input: NET/USB")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
