# 0.1.24

- Restore opt-in continuous Bluetooth advertisement scanning, off by default,
  with voice-activity pauses and preserved manual discovery/GATT connections.
- Update both image flavors to Linux Satellite 1.2.4 using its published source pin.
- Update Tater Embedded to Tater 3.0.14, including the global scanning default,
  per-satellite overrides and original Atom Echo firmware/recovery support.
- Retain the current XMOS audio firmware, wake models, audio watchdog and signed
  appliance rollback. Physical BLE coverage/voice-latency testing remains pending.

# 0.1.23

- Update both satellite-only and Tater Embedded images to Linux Satellite 1.2.3, pinned to its published release commit. Include the new child/teen/adult Hey Tater MWW/OWW/NanoWakeWord/boundary bundle and matching calibration.
- Add negotiated version 3 wake-audio streaming, prioritizing STT verification before optional idle-only trainer collection. Preserve original wake timestamps, cancel stale transfers on reconnect and retain legacy fallback.
- Add the shared wake-audio installation check and expand runtime/source regression coverage for both image flavors.
- Retain Tater 3.0.9, unity microphone input volume, the Pi audio watchdog, physical setup recovery and the checksum-pinned XMOS 1.2.0-dev.13 audio firmware.

# 0.1.21

- Fix missed wake words caused by the legacy PulseAudio microphone boost
  clipping the processed XMOS audio. Use unity input volume in both image
  flavors and retain XMOS gain control.
- Keep the configured wake models, dual-detector confirmation and detection
  thresholds unchanged. Retain XMOS 1.2.0-dev.8 and physical setup recovery.

# 0.1.20

- Add physical setup recovery: five quick action-button clicks followed by a
  five-second hold on the sixth press, with ring feedback and cancellation.
- Read the action button directly from Pi BCM7, independently of voice/server
  connectivity. Reserve its pin instead of unused SPI chip select 1.
- Clear Wi-Fi setup and satellite pairing on confirmation, then reopen the
  setup hotspot while preserving the installed image and embedded Tater data.
- Keep setup reset unavailable during pending or running appliance updates.
- Existing cards may need one additional reboot after OTA to activate the
  action-button pin setting. New images have the setting enabled already.
- Explain the one-time XMOS write/verification delay when firmware changes,
  and how to distinguish it from normal startup and pairing problems.

# 0.1.19

- Enable the IC/VNR stage after the calibrated pre-AEC beam and stereo-reference
  2Y2X AEC using Tater Native XMOS 1.2.0-dev.8 in both image flavors.
- Share the exact XMOS payload with native Sat1 0.7.0-r2; retain direction finding,
  microphone calibration/health, noise suppression, AGC, and protocol 0x11.
- Update the checksum-pinned boot target and preserve dev.1 and 1.1.1 image paths
  for existing signed OTA verifiers. Tater-host hardware checks follow the builds.

# 0.1.18

- Bundle the exact working XMOS 1.2.0-dev.1 image shared with native Sat1
  0.7.0-r1, retaining calibrated pre-AEC beamforming and stereo echo references.
- Support protocol 0x10/0x11 framing, write acknowledgements, and DoA resource
  233 in the SPI reader used by boot verification, buttons, and LEDs.
- Preserve the old factory image path for existing signed OTA verifiers.
- Keep Tater 3.0.9 and Linux Satellite 1.2.1 pinned. Native hardware checks and
  RPi protocol/packaging tests cover this change; RPi hardware testing is pending.

# 0.1.17

- Update both satellite-only and Tater Embedded images to Linux Satellite 1.2.1.
- Fix custom wake-model activation when startup and incoming settings trigger
  overlapping downloads. Cover NanoWakeWord, openWakeWord, custom microWakeWord
  model writes, and boundary-model caching with independent temporary files.
- Verify the concurrency regression tests and the selected MWW + NanoWakeWord
  GRU profile on a running SAT1 Raspberry Pi Zero 2 W.
- Simplify setup documentation, include Home Assistant bridge management, and
  explain wake boundaries and recommended dual-detector wake confirmation.

# 0.1.16

- Update Tater Embedded from Tater 1.1.23 to the stable Tater 3.0.9 release,
  including the refreshed TaterOS UI and current assistant and satellite
  features. Keep the remote-only edge profile for the Raspberry Pi.
- Verify edge-profile startup, WebUI, Redis, and authenticated native-satellite
  connections in an ARM64 Debian Bookworm container with a 512 MiB memory limit.

# 0.1.15

- Show an orange comet chase with amber sparkles while the voice runtime starts.
- Fix SAT1 startup on ordinary USB power when the audio SDK cannot read a
  negotiated USB-PD contract, and remove a 90-second I²C device wait.
- Prevent a login-session audio server from claiming the sound card.
- Fix automatic installation of Tater's XMOS audio firmware after switching
  from ESPHome. Keep flashrom's default write verification and verify the
  running firmware version before starting audio.
- Validate startup, wake detection, and spoken replies on a SAT1 with a
  Raspberry Pi Zero 2 W using the updated shared voice runtime.

# 0.1.14

- Update both SAT1 Raspberry Pi image flavors to Tater Linux Satellite 1.2.0.
- Include ONNX wake engines, shared wake profiles and wake-boundary support.
- Build and bundle the shared Sendspin player with stereo channel routing,
  persistent player state and speech ducking through the private audio server.
- Replace continuous Bluetooth room-presence scanning with on-demand discovery
  and the shared GATT proxy. Pause discovery during appliance OTA as well as
  voice and media work; use BlueZ D-Bus permissions for the voice service.
- Enable the shared runtime's XMOS AEC-aware wake/playback behavior and persist
  live satellite name/room changes alongside the existing setup flow.
- Add compatibility checks against the actual pinned runtime, including an
  ARM64 Debian Bookworm Sendspin build. Physical SAT1 audio and Bluetooth
  testing remains pending.
