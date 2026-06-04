#!/usr/bin/env python3
"""Mute on"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if send_command("PutVolumeMute/on"):
        print("Mute ON")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
