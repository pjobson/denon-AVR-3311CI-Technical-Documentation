# Denon AVR-3311CI Telnet Control Scripts

Bash scripts for controlling the Denon AVR-3311CI via telnet commands.

## Setup

1. Edit `telnet/denon.conf` to set your receiver's IP address:
   ```bash
   DENON_IP="10.10.10.214"
   DENON_PORT="23"
   DENON_TIMEOUT="2"
   ```

2. All scripts are in the `telnet/` directory and are executable.

3. **Requirement:** `nc` (netcat) must be installed.

## Generic Command Sender

| Script | Usage | Description |
|--------|-------|-------------|
| `denon_send.sh` | `./denon_send.sh "COMMAND"` | Send any raw command |

## Power Commands (PW)

| Script | Description |
|--------|-------------|
| `pw_query.sh` | Query power status |
| `pw_on.sh` | Power on |
| `pw_standby.sh` | Power standby |

## Master Volume (MV)

| Script | Usage | Description |
|--------|-------|-------------|
| `mv_query.sh` | | Query volume level |
| `mv_up.sh` | | Volume up |
| `mv_down.sh` | | Volume down |
| `mv_set.sh` | `./mv_set.sh 50` | Set volume (00-99) |

## Mute (MU)

| Script | Description |
|--------|-------------|
| `mu_query.sh` | Query mute status |
| `mu_on.sh` | Mute on |
| `mu_off.sh` | Mute off |

## Input Source Selection (SI)

| Script | Description |
|--------|-------------|
| `si_query.sh` | Query current input |
| `si_set.sh <source>` | Set input (generic) |
| `si_phono.sh` | Phono |
| `si_cd.sh` | CD |
| `si_tuner.sh` | Tuner |
| `si_dvd.sh` | DVD |
| `si_bd.sh` | Blu-ray |
| `si_tv.sh` | TV |
| `si_satcbl.sh` | Satellite/Cable |
| `si_game.sh` | Game |
| `si_game2.sh` | Game 2 |
| `si_dock.sh` | Dock |
| `si_vaux.sh` | V.AUX |
| `si_dvr.sh` | DVR |
| `si_netusb.sh` | NET/USB |
| `si_pandora.sh` | Pandora |
| `si_iradio.sh` | Internet Radio |
| `si_server.sh` | Media Server |
| `si_favorites.sh` | Favorites |

## Surround Mode (MS)

| Script | Description |
|--------|-------------|
| `ms_query.sh` | Query surround mode |
| `ms_set.sh <mode>` | Set mode (generic) |
| `ms_direct.sh` | Direct |
| `ms_pure_direct.sh` | Pure Direct |
| `ms_stereo.sh` | Stereo |
| `ms_mch_stereo.sh` | Multi-channel Stereo |
| `ms_dolby_digital.sh` | Dolby Digital |
| `ms_dolby_plii_cinema.sh` | Dolby Pro Logic II Cinema |
| `ms_dolby_plii_music.sh` | Dolby Pro Logic II Music |
| `ms_dts_surround.sh` | DTS Surround |
| `ms_dts_neo6_cinema.sh` | DTS Neo:6 Cinema |
| `ms_dts_neo6_music.sh` | DTS Neo:6 Music |
| `ms_rock_arena.sh` | Rock Arena DSP |
| `ms_jazz_club.sh` | Jazz Club DSP |
| `ms_video_game.sh` | Video Game |
| `ms_matrix.sh` | Matrix |
| `ms_virtual.sh` | Virtual |

## Channel Volume (CV)

Values: 38-62 (38=-12dB, 50=0dB, 62=+12dB)

| Script | Usage | Description |
|--------|-------|-------------|
| `cv_query.sh` | | Query all channel volumes |
| `cv_set.sh` | `./cv_set.sh FL 50` | Set channel volume |
| `cv_fl_up.sh` | | Front Left up |
| `cv_fl_down.sh` | | Front Left down |
| `cv_fr_up.sh` | | Front Right up |
| `cv_fr_down.sh` | | Front Right down |
| `cv_c_up.sh` | | Center up |
| `cv_c_down.sh` | | Center down |
| `cv_sw_up.sh` | | Subwoofer up |
| `cv_sw_down.sh` | | Subwoofer down |
| `cv_sl_up.sh` | | Surround Left up |
| `cv_sl_down.sh` | | Surround Left down |
| `cv_sr_up.sh` | | Surround Right up |
| `cv_sr_down.sh` | | Surround Right down |

## Tone Control / Audyssey (PS)

### Tone Control

Values: 44-56 (44=-6dB, 50=0dB, 56=+6dB)

| Script | Usage | Description |
|--------|-------|-------------|
| `ps_tone_on.sh` | | Enable tone control |
| `ps_tone_off.sh` | | Disable tone control |
| `ps_bass_up.sh` | | Bass up |
| `ps_bass_down.sh` | | Bass down |
| `ps_bass_set.sh` | `./ps_bass_set.sh 50` | Set bass level |
| `ps_treble_up.sh` | | Treble up |
| `ps_treble_down.sh` | | Treble down |
| `ps_treble_set.sh` | `./ps_treble_set.sh 50` | Set treble level |

### Audyssey

| Script | Description |
|--------|-------------|
| `ps_dyneq_on.sh` | Dynamic EQ on |
| `ps_dyneq_off.sh` | Dynamic EQ off |
| `ps_dynvol_off.sh` | Dynamic Volume off |
| `ps_dynvol_light.sh` | Dynamic Volume Light (evening) |
| `ps_dynvol_medium.sh` | Dynamic Volume Medium |
| `ps_dynvol_heavy.sh` | Dynamic Volume Heavy (midnight) |
| `ps_multeq_audyssey.sh` | MultEQ Audyssey |
| `ps_multeq_flat.sh` | MultEQ Flat |
| `ps_multeq_off.sh` | MultEQ Off |

## Video Settings (VS)

### HDMI Output

| Script | Description |
|--------|-------------|
| `vs_moni_query.sh` | Query HDMI monitor output |
| `vs_moni1.sh` | HDMI Monitor Output 1 |
| `vs_moni2.sh` | HDMI Monitor Output 2 |

### Aspect Ratio

| Script | Description |
|--------|-------------|
| `vs_asp_normal.sh` | Aspect ratio Normal |
| `vs_asp_full.sh` | Aspect ratio Full |

### Resolution

| Script | Description |
|--------|-------------|
| `vs_res_auto.sh` | Resolution Auto |
| `vs_res_480p.sh` | Resolution 480p/576p |
| `vs_res_720p.sh` | Resolution 720p |
| `vs_res_1080i.sh` | Resolution 1080i |
| `vs_res_1080p.sh` | Resolution 1080p |
| `vs_res_1080p24.sh` | Resolution 1080p:24Hz |

### Audio Output

| Script | Description |
|--------|-------------|
| `vs_audio_amp.sh` | HDMI audio to AMP |
| `vs_audio_tv.sh` | HDMI audio to TV |

## Tuner Commands

### Frequency (TF)

| Script | Usage | Description |
|--------|-------|-------------|
| `tf_query.sh` | | Query frequency |
| `tf_up.sh` | | Frequency up |
| `tf_down.sh` | | Frequency down |
| `tf_set.sh` | `./tf_set.sh 101500` | Set frequency (101.5 FM) |

Frequency format: 6 digits. FM: divide by 100 (087500=87.50 MHz). AM: >050000 (105000=1050 kHz).

### Presets (TP)

| Script | Usage | Description |
|--------|-------|-------------|
| `tp_query.sh` | | Query preset |
| `tp_up.sh` | | Preset up |
| `tp_down.sh` | | Preset down |
| `tp_set.sh` | `./tp_set.sh A1` | Select preset |
| `tp_memory.sh` | | Store to preset memory |

### Tuner Mode (TM)

| Script | Description |
|--------|-------------|
| `tm_am.sh` | AM band |
| `tm_fm.sh` | FM band |
| `tm_auto.sh` | Auto tuning mode |
| `tm_manual.sh` | Manual tuning mode |

## Zone 2 Commands

| Script | Usage | Description |
|--------|-------|-------------|
| `z2_query.sh` | | Query Zone 2 status |
| `z2_on.sh` | | Zone 2 power on |
| `z2_off.sh` | | Zone 2 power off |
| `z2_mu_on.sh` | | Zone 2 mute on |
| `z2_mu_off.sh` | | Zone 2 mute off |
| `z2_vol_up.sh` | | Zone 2 volume up |
| `z2_vol_down.sh` | | Zone 2 volume down |
| `z2_vol_set.sh` | `./z2_vol_set.sh 50` | Set Zone 2 volume |
| `z2_source.sh` | `./z2_source.sh CD` | Set Zone 2 input |

## Zone 3 Commands

| Script | Description |
|--------|-------------|
| `z3_query.sh` | Query Zone 3 status |
| `z3_on.sh` | Zone 3 power on |
| `z3_off.sh` | Zone 3 power off |
| `z3_mu_on.sh` | Zone 3 mute on |
| `z3_mu_off.sh` | Zone 3 mute off |

## System Commands

### Sleep Timer

| Script | Description |
|--------|-------------|
| `sleep_query.sh` | Query sleep timer |
| `sleep_off.sh` | Sleep timer off |
| `sleep_30.sh` | Sleep in 30 minutes |
| `sleep_60.sh` | Sleep in 60 minutes |
| `sleep_90.sh` | Sleep in 90 minutes |
| `sleep_120.sh` | Sleep in 120 minutes |

### Eco Mode

| Script | Description |
|--------|-------------|
| `eco_on.sh` | Eco mode on |
| `eco_auto.sh` | Eco mode auto |
| `eco_off.sh` | Eco mode off |

### Quick Select

| Script | Description |
|--------|-------------|
| `quick1.sh` | Quick Select 1 |
| `quick2.sh` | Quick Select 2 |
| `quick3.sh` | Quick Select 3 |
| `quick4.sh` | Quick Select 4 |
| `quick5.sh` | Quick Select 5 |

## Examples

```bash
# Power on the receiver
./telnet/pw_on.sh

# Set volume to 45
./telnet/mv_set.sh 45

# Switch to Blu-ray input
./telnet/si_bd.sh

# Set surround mode to Dolby Digital
./telnet/ms_dolby_digital.sh

# Query current status
./telnet/pw_query.sh
./telnet/mv_query.sh
./telnet/si_query.sh

# Send any raw command
./telnet/denon_send.sh "PWON"
./telnet/denon_send.sh "MV?"
```

## Notes

- Only one telnet connection allowed at a time
- Wait 1 second after power on before sending commands
- Commands should be sent at 50ms+ intervals
- Response time is within 200ms
