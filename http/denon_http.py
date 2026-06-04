#!/usr/bin/env python3
"""
Denon AVR-3311CI HTTP Control Library

This module provides functions for controlling the Denon AVR via HTTP.
"""

import sys
import urllib.request
import urllib.parse
import urllib.error
import xml.etree.ElementTree as ET
from denon_config import BASE_URL, STATUS_URL, COMMAND_URL, ZONE2_COMMAND_URL, ZONE3_COMMAND_URL, DENON_TIMEOUT


def send_command(command: str, zone: str = "main") -> bool:
    """
    Send a command to the Denon AVR via HTTP POST.

    Args:
        command: The command to send (e.g., "PutVolumeMute/on")
        zone: Zone to send command to ("main", "zone2", "zone3")

    Returns:
        True if successful, False otherwise
    """
    if zone == "zone2":
        url = ZONE2_COMMAND_URL
    elif zone == "zone3":
        url = ZONE3_COMMAND_URL
    else:
        url = COMMAND_URL

    data = urllib.parse.urlencode({
        'cmd0': command,
        'cmd1': 'aspMainZone_WebUpdateStatus/'
    }).encode('ascii')

    try:
        req = urllib.request.Request(url, data=data)
        with urllib.request.urlopen(req, timeout=DENON_TIMEOUT) as response:
            return response.status == 200
    except urllib.error.URLError as e:
        print(f"Error: {e}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return False


def get_status() -> dict:
    """
    Get the current status of the Denon AVR.

    Returns:
        Dictionary with status information
    """
    try:
        with urllib.request.urlopen(STATUS_URL, timeout=DENON_TIMEOUT) as response:
            xml_data = response.read().decode('utf-8')
            return parse_status_xml(xml_data)
    except urllib.error.URLError as e:
        print(f"Error: {e}", file=sys.stderr)
        return {}
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return {}


def parse_status_xml(xml_data: str) -> dict:
    """
    Parse the status XML response.

    Args:
        xml_data: XML string from the receiver

    Returns:
        Dictionary with parsed status
    """
    status = {}
    try:
        root = ET.fromstring(xml_data)

        # Power
        power = root.find('.//Power/value')
        if power is not None:
            status['power'] = power.text

        # Zone Power
        zone_power = root.find('.//ZonePower/value')
        if zone_power is not None:
            status['zone_power'] = zone_power.text

        # Input Source
        input_sel = root.find('.//InputFuncSelect/value')
        if input_sel is not None:
            status['input'] = input_sel.text

        # Volume
        master_vol = root.find('.//MasterVolume/value')
        if master_vol is not None:
            status['volume'] = master_vol.text

        # Mute
        mute = root.find('.//Mute/value')
        if mute is not None:
            status['mute'] = mute.text

        # Surround Mode
        surround = root.find('.//selectSurround/value')
        if surround is not None:
            status['surround'] = surround.text

        # Available inputs
        inputs = root.findall('.//InputFuncList/value')
        if inputs:
            status['available_inputs'] = [i.text for i in inputs if i.text]

        # Renamed sources
        renamed = root.findall('.//RenameSource/value')
        if renamed:
            status['renamed_sources'] = [r.text.strip() if r.text else '' for r in renamed]

    except ET.ParseError as e:
        print(f"XML Parse Error: {e}", file=sys.stderr)

    return status


def print_status(status: dict):
    """Pretty print the status dictionary."""
    if not status:
        print("No status available")
        return

    print("=== Denon AVR Status ===")
    print(f"Power:     {status.get('power', 'N/A')}")
    print(f"Input:     {status.get('input', 'N/A')}")
    print(f"Volume:    {status.get('volume', 'N/A')} dB")
    print(f"Mute:      {status.get('mute', 'N/A')}")
    print(f"Surround:  {status.get('surround', 'N/A')}")

    if 'available_inputs' in status:
        print(f"Available: {', '.join(status['available_inputs'])}")


if __name__ == "__main__":
    # Test: print current status
    status = get_status()
    print_status(status)
