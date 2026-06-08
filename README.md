# Denon AVR-3311CI Technical Documentation

Technical documentation for the Denon AVR-3311CI audio/video receiver, including network services, control protocols, and security considerations.

## Device Information

| Property | Value |
|----------|-------|
| Model | AVR-3311CI |
| MAC Address | 00:05:CD:26:46:32 |
| Manufacturer | D&M Holdings |
| IP Address | 10.10.10.214 |
| Telnet Server | BridgeCo AG Telnet server |
| Web Server | GoAhead-Webs (EmbedThis) |
| Firmware Date | ~July 2010 (based on CSS timestamps) |
| SSL/TLS | Obsolete (SSLv3/TLS1.0 - modern clients cannot connect) |

## Open Ports and Services

Based on nmap scan and active probing:

| Port | Protocol | Service | Server Software | Description |
|------|----------|---------|-----------------|-------------|
| 23/tcp | Telnet | BridgeCo AG Telnet | Custom BridgeCo | Primary control interface for receiver commands |
| 80/tcp | HTTP | Web Interface | **GoAhead-Webs** | Browser-based control panel (redirects to /index.asp) |
| 443/tcp | HTTPS | Secure Web Interface | GoAhead-Webs | SSL/TLS - **broken** (uses obsolete SSLv3/TLS1.0) |
| 5000/tcp | UPnP | DLNA/UPnP Media | Unknown | Media streaming and device discovery (no HTTP response) |
| 5001/tcp | Custom | BridgeCo Command | Custom | Returns XML errors - command interface |
| 6666/tcp | Unknown | Unknown | Unknown | No response to probes |
| 8080/tcp | HTTP | Alternate Web | Unknown | Returns "PRESENTATION PAGE" - minimal interface |
| 10100/tcp | Custom | BridgeCo Media API | Custom | **Streaming services XML API** (Internet Radio, Pandora, etc.) |
| 15555/tcp | Unknown | Unknown | Unknown | No response to probes |

### Port 10100 - Media Services API

Returns XML menu for streaming services:
```xml
<view id="browse">
  <text id="title">DENON:[AVR-3311CI]</text>
  <text id="line0" flag="dsB">Favorites</text>
  <text id="line1" flag="dD">Internet Radio</text>
  <text id="line2" flag="dE">Media Server</text>
  <text id="line3" flag="dI">Flickr</text>
  <text id="line4" flag="dH">Napster</text>
  <text id="line5" flag="dN">Pandora</text>
  <text id="line6" flag="dC">Rhapsody</text>
</view>
```

### BridgeCo AG Platform

The AVR-3311CI uses BridgeCo's embedded network media processor platform. BridgeCo (now part of Microchip) provides:

- **DM860 Network Media Processor**: Multi-core processor integrating system controller, audio processing, DRM security, and network I/O
- **JukeBlox Platform**: Internet radio integration (Pandora, Last.FM, Rhapsody, etc.)
- **DLNA/UPnP Compliance**: Network media streaming support
- **Streaming Protocols**: WMS/RTSP, HTTP streaming, AirPlay support

## Control Protocols

### Telnet Control (Port 23)

Primary control interface using ASCII commands.

**Connection Specifications:**
- Port: TCP 23
- Max data length: 135 bytes
- Communication: Half duplex, 10Mbps/100Mbps
- Response time: Within 200ms of command
- Single connection only (one client at a time)

**Command Structure:**
```
COMMAND + PARAMETER + CR (0x0D)
```

**Important Notes:**
- Wait 1 second after `PWON` before sending next command
- Receiver takes ~30 seconds post-power-up before web server is available
- Commands should be sent at 50ms or more intervals
- Only one telnet connection allowed at a time

### Complete Telnet Command Reference

#### Power Commands (PW)

| Command | Description |
|---------|-------------|
| `PW?` | Query power status |
| `PWON` | Power on |
| `PWSTANDBY` | Power standby (**no PWOFF command**) |

#### Master Volume (MV)

| Command | Description |
|---------|-------------|
| `MV?` | Query master volume |
| `MVUP` | Volume up |
| `MVDOWN` | Volume down |
| `MV50` | Set volume to 50 (-30dB) |
| `MV99` | Maximum volume (0dB) |

Volume values: 00-99 (00=min, 99=max). Half-dB steps use 3 digits (e.g., `MV505` = 50.5).

#### Mute (MU)

| Command | Description |
|---------|-------------|
| `MU?` | Query mute status |
| `MUON` | Mute on |
| `MUOFF` | Mute off |

#### Input Source Selection (SI)

| Command | Description |
|---------|-------------|
| `SI?` | Query current input |
| `SIPHONO` | Phono input |
| `SICD` | CD input |
| `SITUNER` | Tuner input |
| `SIDVD` | DVD input |
| `SIBD` | Blu-ray input |
| `SITV` | TV audio input |
| `SISAT/CBL` | Satellite/Cable input |
| `SIGAME` | Game input |
| `SIGAME2` | Game 2 input |
| `SIDOCK` | Dock input |
| `SIV.AUX` | Video Aux input |
| `SIDVR` | DVR input |
| `SINET/USB` | Network/USB input |
| `SIRHAPSODY` | Rhapsody streaming |
| `SINAPSTER` | Napster streaming |
| `SIPANDORA` | Pandora streaming |
| `SILASTFM` | Last.FM streaming |
| `SIFLICKR` | Flickr |
| `SIIRADIO` | Internet Radio |
| `SISERVER` | Media Server |
| `SIFAVORITES` | Favorites |
| `SIAUX1` - `SIAUX7` | Auxiliary inputs 1-7 |
| `SIMPLAY` | Media Player |
| `SIBLUETOOTH` | Bluetooth (newer models) |

#### Surround Mode (MS)

| Command | Description |
|---------|-------------|
| `MS?` | Query surround mode |
| `MSDIRECT` | Direct mode |
| `MSPURE DIRECT` | Pure Direct mode |
| `MSSTEREO` | Stereo mode |
| `MSMCH STEREO` | Multi-channel Stereo |
| `MSDOLBY DIGITAL` | Dolby Digital |
| `MSDOLBY D+` | Dolby Digital Plus |
| `MSDOLBY D+ +EX` | Dolby Digital Plus EX |
| `MSDOLBY HD` | Dolby TrueHD |
| `MSDOLBY HD+EX` | Dolby TrueHD EX |
| `MSDTS SURROUND` | DTS Surround |
| `MSDTS ES DSCRT6.1` | DTS ES Discrete 6.1 |
| `MSDTS ES MTRX6.1` | DTS ES Matrix 6.1 |
| `MSDTS HD` | DTS-HD |
| `MSDTS HD MSTR` | DTS-HD Master Audio |
| `MSDTS NEO:6 C` | DTS Neo:6 Cinema |
| `MSDTS NEO:6 M` | DTS Neo:6 Music |
| `MSROCK ARENA` | Rock Arena DSP |
| `MSJAZZ CLUB` | Jazz Club DSP |
| `MSMONO MOVIE` | Mono Movie |
| `MSMATRIX` | Matrix mode |
| `MSVIDEO GAME` | Video Game mode |
| `MSVIRTUAL` | Virtual mode |

#### Channel Volume (CV) - Speaker Levels

Values: 38-62 where 50=0dB, 62=+12dB, 38=-12dB

| Command | Channel |
|---------|---------|
| `CVFL UP/DOWN/50` | Front Left |
| `CVFR UP/DOWN/50` | Front Right |
| `CVC UP/DOWN/50` | Center |
| `CVSW UP/DOWN/50` | Subwoofer |
| `CVSL UP/DOWN/50` | Surround Left |
| `CVSR UP/DOWN/50` | Surround Right |
| `CVSBL UP/DOWN/50` | Surround Back Left |
| `CVSBR UP/DOWN/50` | Surround Back Right |
| `CVFHL UP/DOWN/50` | Front Height Left |
| `CVFHR UP/DOWN/50` | Front Height Right |
| `CV?` | Query all channel volumes |

#### Tone Control (PS) - Parameter Settings

| Command | Description |
|---------|-------------|
| `PSTONE CTRL ON` | Enable tone control |
| `PSTONE CTRL OFF` | Disable tone control |
| `PSBAS UP/DOWN/50` | Bass (44-56, 50=0dB) |
| `PSTRE UP/DOWN/50` | Treble (44-56, 50=0dB) |
| `PSSWL UP/DOWN/50` | Subwoofer level (38-62) |
| `PSSWL2 UP/DOWN/50` | Subwoofer 2 level |

#### Audyssey Settings (PS)

| Command | Description |
|---------|-------------|
| `PSMULTEQ:AUDYSSEY` | MultEQ Audyssey |
| `PSMULTEQ:BYP.LR` | MultEQ Bypass L/R |
| `PSMULTEQ:FLAT` | MultEQ Flat |
| `PSMULTEQ:OFF` | MultEQ Off |
| `PSDYNEQ ON/OFF` | Dynamic EQ |
| `PSDYNVOL LIT/MED/HEV/OFF` | Dynamic Volume (Light/Medium/Heavy/Off) |
| `PSREFLEV 0/5/10/15` | Reference Level Offset |
| `PSLFC ON/OFF` | Low Frequency Containment |
| `PSCNTAMT UP/DOWN` | Containment Amount |

#### Video Settings (VS)

| Command | Description |
|---------|-------------|
| `VSMONI1` | HDMI Monitor Output 1 |
| `VSMONI2` | HDMI Monitor Output 2 |
| `VSMONI?` | Query monitor output |
| `VSASPNRM` | Aspect Ratio Normal |
| `VSASPFUL` | Aspect Ratio Full |
| `VSSC48P` | Resolution 480p/576p |
| `VSSC72P` | Resolution 720p |
| `VSSC10I` | Resolution 1080i |
| `VSSC10P` | Resolution 1080p |
| `VSSC10P24` | Resolution 1080p:24Hz |
| `VSSCAUTO` | Resolution Auto |
| `VSAUDIO AMP` | HDMI Audio to AMP |
| `VSAUDIO TV` | HDMI Audio to TV |
| `VSVPMAUTO` | Video Processing Auto |
| `VSVPMGAME` | Video Processing Game |
| `VSVPMMOVI` | Video Processing Movie |

#### Tuner Commands (TF/TP/TM)

| Command | Description |
|---------|-------------|
| `TFANUP` | Frequency up |
| `TFANDOWN` | Frequency down |
| `TFAN087500` | Tune to 87.5 MHz FM |
| `TFAN?` | Query frequency |
| `TPANUP` | Preset up |
| `TPANDOWN` | Preset down |
| `TPANA1` | Select preset A1 |
| `TPANMEM` | Store preset |
| `TPAN?` | Query preset |
| `TMANAM` | AM band |
| `TMANFM` | FM band |
| `TMANAUTO` | Auto tuning mode |
| `TMANMANUAL` | Manual tuning mode |

Frequency format: 6 digits. FM: divide by 100 (087500=87.50 MHz). AM: >050000 (e.g., 105000=1050 kHz).

#### Zone 2/3 Commands

| Command | Description |
|---------|-------------|
| `Z2?` | Query Zone 2 status |
| `Z2ON` | Zone 2 power on |
| `Z2OFF` | Zone 2 power off |
| `Z2MU?` | Zone 2 mute query |
| `Z2MUON` | Zone 2 mute on |
| `Z2MUOFF` | Zone 2 mute off |
| `Z2UP/DOWN/50` | Zone 2 volume |
| `Z2CD` / `Z2DVD` etc. | Zone 2 input selection |
| `Z3?` | Query Zone 3 status |
| `Z3ON` / `Z3OFF` | Zone 3 power |
| `Z3MUON` / `Z3MUOFF` | Zone 3 mute |

#### Quick Select / Smart Select

| Command | Description |
|---------|-------------|
| `MSQUICK1` - `MSQUICK5` | Activate Quick Select 1-5 |
| `MSQUICK1 MEMORY` | Store to Quick Select 1 |
| `MSSMART1` - `MSSMART5` | Activate Smart Select 1-5 |
| `MSSMART1 MEMORY` | Store to Smart Select 1 |

#### System Settings

| Command | Description |
|---------|-------------|
| `SSLEV?` | Query sleep timer |
| `SSLEV OFF` | Sleep timer off |
| `SSLEV 030` | Sleep in 30 minutes |
| `SSLEV 060` | Sleep in 60 minutes |
| `SSLEV 090` | Sleep in 90 minutes |
| `SSLEV 120` | Sleep in 120 minutes |
| `STBY15M` | Auto-standby 15 min |
| `STBY30M` | Auto-standby 30 min |
| `STBY60M` | Auto-standby 60 min |
| `STBYOFF` | Auto-standby off |
| `ECO ON/AUTO/OFF` | Eco mode |

### Pioneer AVR Command Comparison

Pioneer receivers use a **different command protocol** but similar concepts. Here's a comparison:

| Function | Denon | Pioneer |
|----------|-------|---------|
| Power On | `PWON` | `PO` |
| Power Off/Standby | `PWSTANDBY` | `PF` |
| Volume Up | `MVUP` | `VU` |
| Volume Down | `MVDOWN` | `VD` |
| Volume Query | `MV?` | `?V` |
| Mute On | `MUON` | `MO` |
| Mute Off | `MUOFF` | `MF` |
| Input Select | `SI[input]` | `[nn]FN` |
| Query Power | `PW?` | `?P` |

**Pioneer Port:** Some models use port 8102 instead of 23.

**Pioneer Input Codes:**
- `00FN` = Phono
- `01FN` = CD
- `04FN` = DVD
- `05FN` = TV/SAT
- `19FN`-`24FN` = HDMI 1-6
- `25FN` = Blu-ray
- `38FN` = Net Radio

**Pioneer Keepalive:** Sends `R` (ready) every ~30 seconds.

Sources: [Pioneer Receiver Notes](https://github.com/rwifall/pioneer-receiver-notes), [Arno Welzel](https://arnowelzel.de/en/control-av-receivers-by-pioneer-over-the-network)

### HTTP Control (Port 80/8080)

**Status Query:**
```http
GET /goform/formMainZone_MainZoneXml.xml
```
Returns XML with power state, input, volume, mute status, and available sources.

**Volume Control:**
```http
POST /MainZone/index.put.asp
Content-Type: application/x-www-form-urlencoded

cmd0=PutMasterVolumeBtn%2F%3E    # Volume Up (0.5 dB)
cmd0=PutMasterVolumeBtn%2F%3C    # Volume Down (0.5 dB)
```

**Mute Control:**
```http
POST /MainZone/index.put.asp
Content-Type: application/x-www-form-urlencoded

cmd0=PutVolumeMute%2Fon&cmd1=aspMainZone_WebUpdateStatus%2F     # Mute On
cmd0=PutVolumeMute%2Foff&cmd1=aspMainZone_WebUpdateStatus%2F    # Mute Off
```

**Known Limitation:** Source selection via HTTP/curl may not function properly on some firmware versions.

## Security

For security vulnerabilities, research findings, and mitigation recommendations, see [security.md](security.md).

## Integration Resources

### Home Automation

- **openHAB**: [Denon/Marantz Binding](https://www.openhab.org/addons/bindings/denonmarantz/)
  - Supports Telnet (port 23) and HTTP API
  - Auto-discovery via mDNS
  - Multi-zone control

- **Home Assistant**: [Denon AVR Integration](https://www.home-assistant.io/integrations/denonavr/)

### Development Libraries

- [phillipsnick/denon-avr](https://github.com/phillipsnick/denon-avr) - PHP library for RS232/Telnet control
- [k3erg/marantz-denon-telnet](https://github.com/k3erg/marantz-denon-telnet) - npm package for telnet control
- [jtangelder/denon-remote](https://github.com/jtangelder/denon-remote) - Node.js telnet control

### Official Protocol Documentation

Denon publishes protocol documentation for various models:
- [AVR-3310CI/AVR-990 Protocol v6.4.0](http://assets.denon.com/DocumentMaster/DE/417_AVR3310CI_AVR990_AVC3310_PROTOCOL_V640.pdf) - Closest to AVR-3311CI
- [AVR-2312/3312 Protocol v7.6.0](https://openrb.com/wp-content/uploads/2012/02/AVR3312CI_AVR3312_PROTOCOL_V7.6.0.pdf)
- [AVR-1713/1613 Protocol v8.6.0](https://assets.denon.com/documentmaster/uk/avr1713_avr1613_protocol_v860.pdf)
- [AVR-4308 Protocol v5.1.0](https://assets.denon.com/documentmaster/us/avr-4308ciserialprotocol_ver510a.pdf)
- [AVR-4520CI Protocol v03](https://assets.denon.com/documentmaster/us/avr4520ci_avr4520_protocol_v03.pdf)
- [AVR-X1000/E300 Protocol v03](https://assets.denon.com/DocumentMaster/UK/AVRX1000_E300_PROTOCOL(1000)_V03.pdf)
- [AVR-3805 Protocol v4.0](https://assets.denon.com/documentmaster/uk/139_avr-3805_rs232.pdf)

### Pioneer Protocol Documentation

- [Pioneer Serial/IP Protocol (SnapAV)](https://www.snapav.com/wcsstore/ExtendedSitesCatalogAssetStore/attachments/documents/Pioneer/ManualsAndGuides/Pioneer%20Serial%20AVR_101P%20Protocol.xlsx)
- [Elite & Pioneer FY13 AVR IP & RS-232](https://www.pioneerelectronics.com/StaticFiles/Custom%20Install/RS-232%20Codes/Av%20Receivers/Elite%20&%20Pioneer%20FY13AVR%20IP%20&%20RS-232%205-8-12.xls)
- [Pioneer Receiver Notes (GitHub)](https://github.com/rwifall/pioneer-receiver-notes)
- [Remote Central - Pioneer RS-232 Sheets](https://files.remotecentral.com/library/22-1/pioneer/receiver/index.html)

## Files in This Repository

| File | Description |
|------|-------------|
| `Denon_AVR-3311_Owners_Manual.pdf` | Official owner's manual |
| `nmap.txt` | Nmap port scan results |
| `nc.txt` | Netcat connectivity test results |
| `README.md` | This documentation |
| `security.md` | Security vulnerabilities, research, and mitigations |
| `http/` | Python 3 HTTP control scripts (43 files) |
| `telnet/` | Bash telnet control scripts (133 files) |

## References

### Denon / D&M Holdings
- [Denon Support](https://support.denon.com/)
- [Microchip DM860 Datasheet](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/dm860db.pdf)
