#!/usr/bin/env python3
"""
Set surround mode
Usage: ./ms_set.py <mode>
"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ./ms_set.py <mode>")
        print("Modes: DIRECT, PURE DIRECT, STEREO, STANDARD, DOLBY DIGITAL, DTS SURROUND")
        print("       MCH STEREO, ROCK ARENA, JAZZ CLUB, MONO MOVIE, MATRIX, VIDEO GAME, VIRTUAL")
        sys.exit(1)

    mode = ' '.join(sys.argv[1:])
    if send_command(f"PutSurroundMode/{mode}"):
        print(f"Surround: {mode}")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
