#!/usr/bin/env python3
"""
Set input source
Usage: ./si_set.py <source>
Sources: PHONO, CD, TUNER, DVD, BD, TV, SAT/CBL, GAME, V.AUX, DOCK, etc.
"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import send_command

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ./si_set.py <source>")
        print("Sources: PHONO, CD, TUNER, DVD, BD, TV, SAT/CBL, GAME, V.AUX, DOCK, NET/USB")
        sys.exit(1)

    source = sys.argv[1]
    if send_command(f"PutZone_InputFunction/{source}"):
        print(f"Input set to {source}")
    else:
        print("Failed", file=sys.stderr)
        sys.exit(1)
