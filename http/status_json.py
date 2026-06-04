#!/usr/bin/env python3
"""Get Denon AVR status as JSON"""
import sys
import json
sys.path.insert(0, sys.path[0])
from denon_http import get_status

if __name__ == "__main__":
    status = get_status()
    print(json.dumps(status, indent=2))
