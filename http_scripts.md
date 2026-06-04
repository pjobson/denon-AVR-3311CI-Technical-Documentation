# Denon AVR-3311CI HTTP Control Scripts

Python scripts for controlling the Denon AVR-3311CI via HTTP API.

## Setup

1. Edit `http/denon_config.py` to set your receiver's IP address:
   ```python
   DENON_IP = "10.10.10.214"
   DENON_PORT = 80
   DENON_TIMEOUT = 5
   ```

2. All scripts are in the `http/` directory and are executable.

3. **Requirement:** Python 3 (uses only standard library - no pip install needed)

## Library Module

| File | Description |
|------|-------------|
| `denon_config.py` | Configuration (IP, port, URLs) |
| `denon_http.py` | HTTP control library with helper functions |

### Using the Library

```python
from denon_http import send_command, get_status, print_status

# Get current status
status = get_status()
print_status(status)

# Send a command
send_command("PutVolumeMute/on")
send_command("PutZone_InputFunction/CD")

# Zone 2 command
send_command("PutZone_OnOff/ON", zone="zone2")
```

## Status Scripts

| Script | Description |
|--------|-------------|
| `status.py` | Print current status (human-readable) |
| `status_json.py` | Print current status as JSON |

### Status Output Example

```
=== Denon AVR Status ===
Power:     ON
Input:     BD
Volume:    -33.5 dB
Mute:      off
Surround:  STEREO
Available: CD, TUNER, DVD, BD, TV, SAT/CBL, GAME, DOCK, V.AUX, NET/USB
```

## Power Commands

| Script | Description |
|--------|-------------|
| `pw_on.py` | Power on |
| `pw_standby.py` | Power standby |

## Volume Commands

| Script | Usage | Description |
|--------|-------|-------------|
| `mv_up.py` | | Volume up (0.5 dB) |
| `mv_down.py` | | Volume down (0.5 dB) |
| `mv_set.py` | `./mv_set.py -30.0` | Set volume in dB (-80.0 to 18.0) |

## Mute Commands

| Script | Description |
|--------|-------------|
| `mu_on.py` | Mute on |
| `mu_off.py` | Mute off |
| `mu_toggle.py` | Toggle mute (queries status first) |

## Input Source Selection

| Script | Description |
|--------|-------------|
| `si_set.py <source>` | Set input (generic) |
| `si_phono.py` | Phono |
| `si_cd.py` | CD |
| `si_tuner.py` | Tuner |
| `si_dvd.py` | DVD |
| `si_bd.py` | Blu-ray |
| `si_tv.py` | TV |
| `si_satcbl.py` | SAT/CBL |
| `si_game.py` | Game |
| `si_dock.py` | Dock |
| `si_vaux.py` | V.AUX |
| `si_netusb.py` | NET/USB |

## Surround Mode

| Script | Description |
|--------|-------------|
| `ms_set.py <mode>` | Set mode (generic) |
| `ms_direct.py` | Direct |
| `ms_pure_direct.py` | Pure Direct |
| `ms_stereo.py` | Stereo |
| `ms_mch_stereo.py` | Multi-channel Stereo |
| `ms_dolby_digital.py` | Dolby Digital |
| `ms_dts_surround.py` | DTS Surround |
| `ms_movie.py` | Movie |
| `ms_music.py` | Music |
| `ms_game.py` | Game |

## Zone 2 Commands

| Script | Usage | Description |
|--------|-------|-------------|
| `z2_on.py` | | Zone 2 power on |
| `z2_off.py` | | Zone 2 power off |
| `z2_vol_up.py` | | Zone 2 volume up |
| `z2_vol_down.py` | | Zone 2 volume down |
| `z2_mu_on.py` | | Zone 2 mute on |
| `z2_mu_off.py` | | Zone 2 mute off |
| `z2_source.py` | `./z2_source.py CD` | Zone 2 input source |

## Zone 3 Commands

| Script | Description |
|--------|-------------|
| `z3_on.py` | Zone 3 power on |
| `z3_off.py` | Zone 3 power off |

## HTTP API Reference

### Status Endpoint

```
GET /goform/formMainZone_MainZoneXml.xml
```

Returns XML with current status including power, input, volume, mute, and surround mode.

### Command Endpoint

```
POST /MainZone/index.put.asp
Content-Type: application/x-www-form-urlencoded

cmd0=<command>&cmd1=aspMainZone_WebUpdateStatus/
```

### Common Commands

| Command | Description |
|---------|-------------|
| `PutZone_OnOff/ON` | Power on |
| `PutZone_OnOff/OFF` | Power standby |
| `PutMasterVolumeBtn/>` | Volume up |
| `PutMasterVolumeBtn/<` | Volume down |
| `PutMasterVolumeSet/-30.0` | Set volume to -30 dB |
| `PutVolumeMute/on` | Mute on |
| `PutVolumeMute/off` | Mute off |
| `PutZone_InputFunction/CD` | Select CD input |
| `PutSurroundMode/STEREO` | Set stereo mode |

### Zone URLs

| Zone | URL |
|------|-----|
| Main | `/MainZone/index.put.asp` |
| Zone 2 | `/Zone2/index.put.asp` |
| Zone 3 | `/Zone3/index.put.asp` |

## Examples

```bash
# Get current status
./http/status.py

# Get status as JSON (for scripting)
./http/status_json.py | jq '.volume'

# Power on
./http/pw_on.py

# Set volume to -35 dB
./http/mv_set.py -35.0

# Switch to Blu-ray input
./http/si_bd.py

# Set surround mode to Dolby Digital
./http/ms_dolby_digital.py

# Turn on Zone 2
./http/z2_on.py
```

## Notes

- HTTP API responds faster than telnet for status queries
- Volume is set in dB (-80.0 to 18.0)
- ~30 second delay after power-on before web server responds
- No authentication required (security risk - isolate network)
- Uses only Python standard library (no external dependencies)
