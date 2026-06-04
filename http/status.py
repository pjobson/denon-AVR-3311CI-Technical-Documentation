#!/usr/bin/env python3
"""Get Denon AVR status"""
import sys
sys.path.insert(0, sys.path[0])
from denon_http import get_status, print_status

if __name__ == "__main__":
    status = get_status()
    print_status(status)
