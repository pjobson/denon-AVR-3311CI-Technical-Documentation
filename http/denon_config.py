#!/usr/bin/env python3
"""Denon AVR-3311CI HTTP Configuration"""

DENON_IP = "10.10.10.214"
DENON_PORT = 80
DENON_TIMEOUT = 5

# Base URLs
BASE_URL = f"http://{DENON_IP}:{DENON_PORT}"
STATUS_URL = f"{BASE_URL}/goform/formMainZone_MainZoneXml.xml"
COMMAND_URL = f"{BASE_URL}/MainZone/index.put.asp"
ZONE2_COMMAND_URL = f"{BASE_URL}/Zone2/index.put.asp"
ZONE3_COMMAND_URL = f"{BASE_URL}/Zone3/index.put.asp"
