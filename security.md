# Denon AVR-3311CI Security Documentation

Security vulnerabilities, research findings, and mitigation recommendations for the Denon AVR-3311CI audio/video receiver.

## Security Vulnerabilities and Concerns

### Critical: No Authentication

The Denon AVR-3311CI has **no authentication** on any of its control interfaces:
- Telnet (port 23): No password required
- HTTP (port 80/8080): No login required
- UPnP (port 5000): No authentication by design

**Risk:** Any device on the local network can control the receiver.

### GoAhead-Webs Vulnerabilities (Port 80)

The AVR-3311CI uses **GoAhead-Webs**, an embedded web server by EmbedThis. This server has numerous critical vulnerabilities. The firmware appears to be from ~2010, predating all patches.

#### CVE-2017-17562 - Remote Code Execution (Critical)

Allows attackers to run arbitrary code by exploiting CGI script handling. Attackers send a malicious request that tricks the server into loading a harmful library via the `LD_PRELOAD` function.

**CVSS:** 9.8 (Critical)
**Affected:** GoAhead versions before 3.6.5
**Note:** Millions of IoT devices remain unpatched.

Source: [Huntress - GoAhead Vulnerability](https://www.huntress.com/threat-library/vulnerabilities/goahead-vulnerability)

#### CVE-2021-42342 - Unrestricted File Upload (Critical)

An unrestricted file upload vulnerability due to improper validation of user form variables. This is an incomplete fix for CVE-2017-17562.

**CVSS:** 10.0 (Critical)
**Impact:** Remote unauthenticated code execution

Source: [SecPod - GoAhead Vulnerabilities](https://www.secpod.com/blog/goahead-web-server-vulnerabilities)

#### CVE-2019-5096 & CVE-2019-5097 - Use-After-Free / DoS

- **CVE-2019-5096**: Use-after-free during HTTP request processing, leading to code execution
- **CVE-2019-5097**: Denial of service via crafted HTTP request causing infinite loop (100% CPU)

Source: [Talos Intelligence - GoAhead Vulnerabilities](https://blog.talosintelligence.com/vulnerability-spotlight-embedthis-goahead/)

#### CVE-2019-16645 - Host Header Injection

The `Host` header values are implicitly trusted, enabling host header injection attacks and domain fronting.

**Tested on:** GoAhead 2.5.0 (Cisco Switches, NetGear routers)

Source: [GitHub - GoAhead HTTP Header Injection](https://github.com/Ramikan/Vulnerabilities/blob/master/GoAhead%20Web%20server%20HTTP%20Header%20Injection)

### Known CVEs for Denon AVR Products

#### CVE: XSS in Denon AVR-3313CI

A cross-site scripting (XSS) vulnerability exists in `s_network.asp` in the Denon AVR-3313CI (similar model to AVR-3311CI) that allows remote attackers to inject arbitrary web script or HTML via the `Friendlyname` parameter.

**Affected Endpoint:** `/s_network.asp`

**Mitigation:** Network isolation; do not expose to untrusted networks.

Source: [CVE Details - Denon AVR-3313CI](https://www.cvedetails.com/product/29457/Denon-Avr-3313ci.html)

### UPnP Security Risks (Port 5000)

UPnP was designed for trusted home networks with **no authentication**.

**Known Issues:**
- Any device/malware can request port forwarding from router
- Potential for DDoS amplification attacks
- 2013 Rapid7 research found 80M+ vulnerable devices globally

**Related CVEs:**
- **CVE-2020-10923**: UPnP authentication bypass on port 5000 (NETGEAR, but pattern applies)
- **CVE-2020-10924**: Related UPnP exploitation

Source: [SANS - TCP/5000 The OTHER UPNP Port](https://isc.sans.edu/diary/17763)

### SSL/TLS Vulnerabilities (Port 443)

The HTTPS service uses **obsolete cryptographic protocols**. Nmap cipher enumeration reveals:

#### Protocol & Certificate Analysis

| Property | Value | Rating |
|----------|-------|--------|
| Protocols | SSLv3 + TLSv1.0 | **F** |
| RSA Key Size | 1023 bits | **F** (should be 2048+) |
| Certificate Signature | MD5 | **F** (broken hash) |
| Forward Secrecy | Not supported | **F** |

#### Ciphers Offered (All Rated F)

```
TLS_RSA_WITH_AES_256_CBC_SHA (rsa 1023) - F
TLS_RSA_WITH_AES_128_CBC_SHA (rsa 1023) - F
TLS_RSA_WITH_RC4_128_MD5 (rsa 1023) - F
TLS_RSA_WITH_RC4_128_SHA (rsa 1023) - F
TLS_RSA_WITH_3DES_EDE_CBC_SHA (rsa 1023) - F
```

#### Specific Attack Vectors

| Attack | CVE | Description | Practical Risk |
|--------|-----|-------------|----------------|
| **POODLE** | CVE-2014-3566 | Padding oracle on SSLv3 CBC ciphers | Moderate - requires MITM + JS injection |
| **BEAST** | CVE-2011-3389 | IV chaining weakness in TLS 1.0 CBC | Low - mitigated in modern browsers |
| **SWEET32** | CVE-2016-2183 | Birthday attack on 3DES 64-bit blocks | Low - requires ~32GB captured traffic |
| **RC4 Attacks** | Multiple | RC4 keystream biases | Moderate - RC4 is completely broken |
| **Weak RSA** | - | 1023-bit key potentially factorable | Low but theoretically possible |

**Nmap warnings:**
- 64-bit block cipher 3DES vulnerable to SWEET32 attack
- Broken cipher RC4 is deprecated by RFC 7465
- CBC-mode cipher in SSLv3 (CVE-2014-3566)
- Ciphersuite uses MD5 for message integrity
- Forward Secrecy not supported by any cipher
- Insecure certificate signature (MD5)

#### Practical Assessment

**These SSL vulnerabilities are largely academic for this device.** Here's why:

1. **Port 80 (HTTP) has no authentication** - attacker can just use that directly
2. **Port 23 (Telnet) has no authentication** - full control without any encryption
3. SSL attacks (POODLE, BEAST) require MITM position + JavaScript injection + victim actively using HTTPS

If an attacker has MITM capability on your network, they would simply intercept HTTP traffic on port 80 or send telnet commands directly - no need to break SSL.

**The real security risk is the complete lack of authentication on all interfaces, not the broken SSL.**

**Mitigation:** Do not rely on HTTPS for security; use port 80 on isolated network only.

### Telnet Server Vulnerabilities

The BridgeCo AG Telnet server is a custom implementation. While not directly affected by the recent GNU InetUtils vulnerability (CVE-2026-24061), general telnet risks apply:

- **No encryption**: All commands sent in cleartext
- **No authentication**: Anyone on network can connect
- **Single session**: Only one connection allowed (DoS potential)

### Real-World Exploitation Reports

Reports exist of Denon receivers being compromised:
- Units powering on at random times
- Zones renamed to inappropriate content
- Volume manipulation
- Possible vectors: HEOS cloud service, compromised accounts, or network intrusion

Source: [AVForums - Denon Amp hacked into?](https://www.avforums.com/threads/denon-amp-hacked-into.2014369/)

## Security Research: Shell Access Investigation

This section documents active security research conducted to determine if remote shell access is achievable on this device.

### Research Objective

Investigate whether shell-level access can be obtained on the AVR-3311CI through network-based attack vectors, given that:
- The device is running outdated firmware (~2010)
- Multiple known CVEs affect the GoAhead web server
- No authentication exists on any interface

### Attack Surface Summary

| Port | Service | Shell Access Viable | Notes |
|------|---------|---------------------|-------|
| 23 | Telnet | **No** | Strictly limited to Denon protocol |
| 80 | HTTP/GoAhead | **No** | No CGI scripts; goform handlers only |
| 443 | HTTPS | **No** | Same as port 80, broken SSL |
| 5000 | UPnP | **No** | No response to probes |
| 5001 | BridgeCo | **No** | Returns XML errors only |
| 6666 | Unknown | **No** | Silent - no response |
| 8080 | HTTP | **No** | UPnP presentation only |
| 10100 | Media API | **No** | Streaming service menu only |
| 15555 | Unknown | **No** | Silent - no response |

### Telnet Interface Analysis (Port 23)

The BridgeCo AG Telnet server accepts only Denon protocol commands. Extensive testing was performed to find hidden functionality or command injection vectors.

#### Commands Tested

Standard protocol commands return expected results:
```
PW? → PWON
MV? → MV52MVMAX 98
```

#### Shell Escape Attempts

The following commands were tested and returned no response (indicating rejection):

**Direct shell commands:**
```
!sh, !help, SHELL?, CMD?, EXEC?, ROOT?, ADMIN?
```

**Command injection attempts:**
```
;ls, |ls, `id`, ;id
```

**Debug/diagnostic commands:**
```
DEBUG?, DIAG?, TEST?, SYSTEM?, SYSINFO?, VERSION?, FIRMWARE?
MAINT?, MAINTENANCE?, SERVICE?, CONFIG?, DUMP?, LOG?
```

**BridgeCo-specific attempts:**
```
BCO, BRIDGECO, BCOVERSION, ENABLE, DISABLE
SERIAL, UART, CONSOLE, TERM, TERMINAL
```

**Result:** The telnet interface is a closed protocol parser that only recognizes documented Denon commands. No shell escape or command injection vectors were found.

### GoAhead Web Server Analysis (Port 80)

#### CVE-2017-17562 Assessment

This critical RCE vulnerability (CVSS 9.8) allows arbitrary code execution via `LD_PRELOAD` injection in CGI script handling.

**Applicability to AVR-3311CI:** **Not exploitable**

The vulnerability requires:
1. CGI scripts accessible via `/cgi-bin/` endpoint
2. Ability to pass environment variables through multipart form data

Testing results:
```bash
$ curl -s -o /dev/null -w "%{http_code}" "http://10.10.10.214/cgi-bin/"
404

$ curl -s -o /dev/null -w "%{http_code}" "http://10.10.10.214/cgi/"
404
```

The AVR-3311CI uses GoAhead's `goform` handlers instead of CGI scripts:
```bash
$ curl -s -o /dev/null -w "%{http_code}" "http://10.10.10.214/goform/"
200
```

Goform handlers are internal C functions compiled into the firmware, not external executables. The `LD_PRELOAD` attack vector does not apply.

#### Goform Handler Enumeration

Active handlers discovered:
```
formMainZone_MainZoneXml.xml    - Zone 1 status (XML)
formZone2_Zone2Xml.xml          - Zone 2 status (XML)
formZone3_Zone3Xml.xml          - Zone 3 status (XML)
formNetAudio_StatusXml.xml      - Network audio status
formTuner_TunerXml.xml          - Tuner status
formTuner_HdXml.xml             - HD Radio status
formDIRACT_DTEFACT.xml          - Unknown (returns 200)
```

Handlers returning "Form not defined" (false positives - HTTP 200 but error body):
```
test, debug, admin, shell, cmd
```

#### Command Injection Testing

POST endpoint `/MainZone/index.put.asp` was tested:
```bash
$ curl -X POST -d "cmd0=PutSystem/Cmd&ZoneName=;id" \
  "http://10.10.10.214/MainZone/index.put.asp"
# No response - command not processed

$ curl -X POST -d "cmd0=PutSystem/Cmd&ZoneName=\`id\`" \
  "http://10.10.10.214/MainZone/index.put.asp"
# No response - backticks not interpreted
```

**Result:** No command injection vectors found in HTTP interface.

### UPnP Service Analysis (Ports 5000/8080)

#### Device Description

The UPnP device descriptor reveals a DLNA Media Renderer:
```
GET http://10.10.10.214:8080/description.xml

<deviceType>urn:schemas-upnp-org:device:MediaRenderer:1</deviceType>
<friendlyName>DENON:[AVR-3311CI]</friendlyName>
<modelName>AVR-3311</modelName>
<serialNumber>0005CD264632</serialNumber>
<UDN>uuid:5f9ec1b3-ff59-19bb-8530-0005cd264632</UDN>
```

#### Available SOAP Services

| Service | Control URL | Description |
|---------|-------------|-------------|
| RenderingControl | `/RenderingControl/ctrl` | Volume, mute, EQ |
| ConnectionManager | `/ConnectionManager/ctrl` | Media connections |
| AVTransport | `/AVTransport/ctrl` | Playback control |
| X_HtmlPageHandler | `/HtmlPageHandler/ctrl` | D&M custom - device config |
| X_WholeHomeAudio | `/WholeHomeAudio/ctrl` | D&M custom - multi-room |

#### HtmlPageHandler Actions

This D&M Holdings custom service exposes:
- `actHtmlDeviceName` - Set device name
- `actHtmlRefresh` - Refresh page
- `actHtmlTcpip` - Network configuration (DHCP, IP, DNS, Gateway, Proxy)
- `actHtmlIrControl` - IR command injection

#### Command Injection via UPnP

Tested command injection through SOAP actions:
```bash
$ curl -X POST \
  -H "SOAPAction: \"urn:schemas-dm-holdings-com:service:X_HtmlPageHandler:1#actHtmlDeviceName\"" \
  -d '<argHtmlDeviceName>;id;whoami;</argHtmlDeviceName>' \
  "http://10.10.10.214:8080/HtmlPageHandler/ctrl"

# Response: UPnPError errorCode 401 (Invalid Action)
```

#### AVTransport File URI Test

Tested if `file://` URIs could be loaded:
```bash
$ curl -X POST \
  -H "SOAPAction: \"urn:schemas-upnp-org:service:AVTransport:1#SetAVTransportURI\"" \
  -d '<CurrentURI>file:///etc/passwd</CurrentURI>' \
  "http://10.10.10.214:8080/AVTransport/ctrl"

# Response: UPnPError errorCode 600 (Argument Value Invalid)
```

**Result:** UPnP services properly validate input and reject file:// URIs and injection attempts.

### Unknown Port Investigation

#### Port 6666
```bash
$ echo -e "GET / HTTP/1.0\r\n\r\n" | nc -w 3 10.10.10.214 6666
# No response

$ nc -w 3 10.10.10.214 6666 < /dev/null | xxd
# No data
```

#### Port 15555
```bash
$ echo -e "GET / HTTP/1.0\r\n\r\n" | nc -w 3 10.10.10.214 15555
# No response

$ nc -w 3 10.10.10.214 15555 < /dev/null | xxd
# No data
```

**Result:** Both ports accept connections but do not respond to any probes. Likely internal services or disabled functionality.

### Port 10100 Media API

Returns XML menu for streaming services:
```bash
$ curl -s "http://10.10.10.214:10100/"
# Connection reset - no HTTP interface

$ curl -s "http://10.10.10.214:10100/?cmd=status"
# Connection reset

$ curl -s "http://10.10.10.214:10100/debug"
# Connection reset
```

The port only responds to the BridgeCo proprietary protocol, not HTTP.

### Conclusions

#### Why Network-Based Shell Access Is Not Viable

1. **No CGI Scripts**: The GoAhead RCE vulnerabilities (CVE-2017-17562, CVE-2021-42342) require CGI script execution. This device uses compiled goform handlers instead.

2. **Closed Protocol**: The telnet interface is a strict command parser that only recognizes Denon ASCII protocol commands. There is no shell or command interpreter accessible.

3. **Proper Input Validation**: UPnP SOAP services validate arguments and reject malformed input with appropriate error codes.

4. **No Debug Interfaces**: Common embedded debug commands (via telnet, HTTP, or UPnP) are not exposed.

5. **Silent Ports**: Unknown ports 6666 and 15555 do not respond to any protocol probes.

### Recommended Path: Physical Access

For shell access on this device, physical hardware access is required:

#### UART Console Access

Most BridgeCo-based devices have UART debug headers on the PCB:

1. **Open the unit** and locate UART pins (typically 4-pin header: VCC, TX, RX, GND)
2. **Identify voltage levels** - likely 3.3V (do not use 5V or damage will occur)
3. **Connect USB-TTL adapter** (e.g., FTDI FT232, CP2102)
4. **Common baud rates**: 115200, 57600, 38400, 9600
5. **Terminal settings**: 8N1 (8 data bits, no parity, 1 stop bit)

Many embedded Linux systems provide an unprotected root shell on UART.

#### SPI Flash Extraction

Extract and analyze the firmware:

1. **Identify flash chip** - likely Winbond or similar SPI flash
2. **Use hardware tools** - Bus Pirate, flashrom, or dedicated SPI programmer
3. **Dump contents**: `flashrom -p buspirate_spi:dev=/dev/ttyUSB0 -r firmware.bin`
4. **Analyze with binwalk**: `binwalk -e firmware.bin`

This allows:
- Filesystem extraction
- Binary analysis
- Credential discovery
- Modified firmware creation

#### JTAG Debugging

If UART is protected:

1. Locate JTAG header on PCB (typically 10 or 20 pin)
2. Use OpenOCD with appropriate adapter
3. Dump memory and analyze bootloader

### Hardware Hacking Resources

- [Hardware Hacking 101: Getting a root shell via UART](https://riverloopsecurity.com/blog/2020/01/hw-101-uart/)
- [Hardware Hacking Tutorial: Dumping and Reversing Firmware](https://ivanorsolic.github.io/post/hardwarehacking1/)
- [Firmware Dumping Techniques](https://swisskyrepo.github.io/HardwareAllTheThings/firmware/firmware-dumping/)
- [JTAG/UART in IoT Security](https://link.springer.com/article/10.1007/s43926-023-00045-2)

## Mitigation Recommendations

### Network Isolation (Critical)

1. **VLAN Segmentation**: Place AVR on isolated IoT VLAN
2. **Firewall Rules**: Block inbound connections from untrusted networks
3. **No Internet Exposure**: Never port-forward any AVR services to the internet

### Port-Specific Recommendations

| Port | Recommendation |
|------|----------------|
| 23 (Telnet) | Allow only from trusted automation controllers |
| 80/443 (HTTP) | Allow only from trusted management IPs |
| 5000 (UPnP) | Block if DLNA not needed; restrict to media servers only |
| 5001, 6666, 10100, 15555 | Block unless functionality needed |
| 8080 | Same as port 80 |

### Firmware Updates

Check for firmware updates periodically:
1. Press MENU on remote
2. Navigate to: Manual Setup > Option Setup > Firmware Update > Update Check

**Note:** The AVR-3311CI is an older model (2010 era). Security patches may no longer be available. Network isolation is the primary defense.

### Disable Unused Features

- Disable HEOS/network features if not used
- Disable UPnP on router if not needed for media streaming

## References

### Denon / D&M Holdings
- [Denon Support](https://support.denon.com/)
- [CVE Details - Denon](https://www.cvedetails.com/vendor/14270/Denon.html)

### GoAhead-Webs Vulnerabilities
- [CVE Details - EmbedThis GoAhead](https://www.cvedetails.com/vulnerability-list/vendor_id-15326/product_id-31401/Embedthis-Goahead.html)
- [Huntress - GoAhead CVE-2017-17562](https://www.huntress.com/threat-library/vulnerabilities/goahead-vulnerability)
- [Industrial Cyber - GoAhead Security Flaws](https://industrialcyber.co/critical-infrastructure/critical-security-flaws-found-in-goahead-web-server-deployed-across-iot-embedded-ics-devices/)
- [Nozomi Networks - GoAhead Analysis](https://www.nozominetworks.com/blog/security-flaws-discovered-in-goahead-might-affect-web-servers-over-embedded-iot-devices)

### UPnP Security
- [PentestPad - Port 5000](https://www.pentestpad.com/port-exploit/port-5000-upnp-docker-registry-custom-apis)
- [SANS - TCP/5000 UPnP](https://isc.sans.edu/diary/17763)

### SSL/TLS Vulnerabilities
- [Qualys - SSL 3 killed by POODLE](https://blog.qualys.com/product-tech/2014/10/15/ssl-3-is-dead-killed-by-the-poodle-attack)
- [Acunetix - TLS Vulnerabilities & Attacks](https://www.acunetix.com/blog/articles/tls-vulnerabilities-attacks-final-part/)
- [A10 Networks - BEAST to POODLE](https://www.a10networks.com/blog/cve-2014-3566-beast-poodle-or-dancing-beast/)
- [GitHub - POODLE PoC](https://github.com/mpgn/poodle-PoC)
