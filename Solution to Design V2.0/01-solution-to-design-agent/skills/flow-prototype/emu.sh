#!/usr/bin/env bash
# emu.sh: one emulator session for the whole run (build proofs, F9, change rounds, E8, E9).
#
#   emu.sh up <AVD> [LOG]          reuse the running emulator, or start one read-only and wait for boot
#   emu.sh fresh <APK> <PKG> [LOG] install over the old build and clear the app's data (a clean start, no reboot)
#   emu.sh net [LOG]               check the emulator's network, name lookup included; exit 1 when it is broken
#   emu.sh down [LOG]              shut it down (only at the end of the run, or when stopping for the day)
#
# LOG (optional) is <run>/_operator/scratch/emu.log: one line per call with the seconds it took,
# so the scorecard can show where time went.
set -euo pipefail
SDK="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
ADB="$SDK/platform-tools/adb"; EMU="$SDK/emulator/emulator"
t0=$(date +%s)
log() { local msg="$(date '+%F %H:%M:%S') $1 ($(( $(date +%s) - t0 ))s)"; echo "$msg"; [ -n "${LOGF:-}" ] && echo "$msg" >> "$LOGF" || true; }
running() { "$ADB" devices | awk 'NR>1 && /^emulator-/ && $2=="device"' | grep -q .; }

case "${1:-}" in
  up)
    AVD="${2:?AVD name}"; LOGF="${3:-}"
    if running; then log "emu up: reused the running emulator"; exit 0; fi
    nohup "$EMU" -avd "$AVD" -read-only -no-snapshot-save -no-boot-anim -no-audio >/dev/null 2>&1 &
    "$ADB" wait-for-device
    until [ "$("$ADB" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; do sleep 2; done
    "$ADB" shell settings put global window_animation_scale 0 >/dev/null 2>&1 || true
    "$ADB" shell settings put global transition_animation_scale 0 >/dev/null 2>&1 || true
    "$ADB" shell settings put global animator_duration_scale 0 >/dev/null 2>&1 || true
    log "emu up: started $AVD" ;;
  fresh)
    APK="${2:?APK}"; PKG="${3:?package}"; LOGF="${4:-}"
    running || { echo "no emulator: run 'emu.sh up <AVD>' first" >&2; exit 1; }
    "$ADB" install -r -d "$APK" >/dev/null
    "$ADB" shell pm clear "$PKG" >/dev/null
    log "emu fresh: installed $(basename "$APK"), cleared $PKG" ;;
  net)
    LOGF="${2:-}"
    running || { echo "no emulator" >&2; exit 1; }
    if "$ADB" shell ping -c1 -W3 google.com >/dev/null 2>&1; then log "emu net: ok"; exit 0; fi
    if "$ADB" shell ping -c1 -W3 8.8.8.8 >/dev/null 2>&1; then log "emu net: name lookup broken (ping by number works): run emu.sh down, then up"; else log "emu net: no network"; fi
    exit 1 ;;
  down)
    LOGF="${2:-}"
    running && "$ADB" emu kill >/dev/null 2>&1 || true
    log "emu down" ;;
  *) sed -n '2,11p' "$0"; exit 2 ;;
esac
