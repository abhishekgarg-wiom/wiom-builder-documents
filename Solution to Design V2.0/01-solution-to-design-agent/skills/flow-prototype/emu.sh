#!/usr/bin/env bash
# emu.sh: one emulator session for the whole run (build proofs, F9, change rounds, E8, E9).
#
#   emu.sh up [AVD] [LOG]          reuse the running emulator, or start one read-only and wait for boot
#                                  (no AVD: the last one LOG names, else the only AVD there is)
#   emu.sh fresh <APK> <PKG> [LOG] install over the old build and clear the app's data (a clean start, no reboot)
#   emu.sh net [--fix] [LOG] [APK PKG]  check the network, name lookup included; exit 1 when it is broken.
#                                  --fix: when broken, down, up and fresh (the last APK and package LOG names)
#   emu.sh down [LOG]              shut it down (only at the end of the run, or when stopping for the day)
#
# LOG (optional, or $EMU_LOG) is <run>/_operator/scratch/emu.log: one line per call with the seconds it took,
# so the scorecard can show where time went. On macOS `up` keeps the Mac awake while the emulator runs.
set -euo pipefail
SDK="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
ADB="$SDK/platform-tools/adb"; EMU="$SDK/emulator/emulator"
CAFF="${CAFFEINATE-caffeinate}"; BOOT_POLL="${EMU_BOOT_POLL:-2}"
t0=$(date +%s)
log() { local msg="$(date '+%F %H:%M:%S') $1 ($(( $(date +%s) - t0 ))s)"; echo "$msg"; [ -n "${LOGF:-}" ] && echo "$msg" >> "$LOGF" || true; }
running() { "$ADB" devices | awk 'NR>1 && /^emulator-/ && $2=="device"' | grep -q .; }
last_avd() { [ -f "${1:-}" ] || return 0
  { grep -oE 'emu up: (started [^ ]+|reused .*\(AVD [^)]+\))' "$1" || true; } | tail -1 | sed -E 's/.*started //; s/.*\(AVD //; s/\)$//'; }
last_fresh() { [ -f "${1:-}" ] || return 0; { grep 'emu fresh:' "$1" || true; } | tail -1; }
awake() {  # macOS: no idle sleep while pid $1 lives (one caffeinate per pid)
  [ -n "$CAFF" ] && [ -n "${1:-}" ] && command -v "$CAFF" >/dev/null 2>&1 || return 0
  pgrep -f "$CAFF -is -w $1\$" >/dev/null 2>&1 && return 0
  nohup "$CAFF" -is -w "$1" >/dev/null 2>&1 &
}
is_log() { case "${1:-}" in *.log|*/*) return 0 ;; esac; [ -f "${1:-}" ]; }

do_up() {
  if running; then
    local name; name=$("$ADB" emu avd name 2>/dev/null | head -1 | tr -d '\r' || true)
    awake "$(pgrep -f 'qemu-system' 2>/dev/null | head -1 || true)"
    log "emu up: reused the running emulator${name:+ (AVD $name)}"; return 0
  fi
  [ -n "$AVD" ] || AVD=$(last_avd "${LOGF:-}")
  if [ -z "$AVD" ]; then
    local avds; avds=$("$EMU" -list-avds 2>/dev/null || true)
    [ "$(printf '%s\n' "$avds" | grep -c .)" = "1" ] && AVD="$avds"
  fi
  [ -n "$AVD" ] || { echo "emu up: no AVD name given, none in the log, and not exactly one AVD: emu.sh up <AVD> [LOG]" >&2; exit 2; }
  nohup "$EMU" -avd "$AVD" -read-only -no-snapshot-save -no-boot-anim -no-audio >/dev/null 2>&1 &
  awake $!
  "$ADB" wait-for-device
  until [ "$("$ADB" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; do sleep "$BOOT_POLL"; done
  "$ADB" shell settings put global window_animation_scale 0 >/dev/null 2>&1 || true
  "$ADB" shell settings put global transition_animation_scale 0 >/dev/null 2>&1 || true
  "$ADB" shell settings put global animator_duration_scale 0 >/dev/null 2>&1 || true
  log "emu up: started $AVD"
}
do_fresh() {
  running || { echo "no emulator: run 'emu.sh up <AVD>' first" >&2; exit 1; }
  "$ADB" install -r -d "$APK" >/dev/null
  "$ADB" shell pm clear "$PKG" >/dev/null
  log "emu fresh: installed $(basename "$APK"), cleared $PKG (apk $APK)"
}
do_down() {
  running && "$ADB" emu kill >/dev/null 2>&1 || true
  for _ in $(seq 30); do running || break; sleep "$BOOT_POLL"; done
  log "emu down"
}
net_ok() { running && "$ADB" shell ping -c1 -W3 google.com >/dev/null 2>&1; }

case "${1:-}" in
  up)
    AVD="${2:-}"; LOGF="${3:-${EMU_LOG:-}}"
    if [ -z "${3:-}" ] && is_log "$AVD"; then LOGF="$AVD"; AVD=""; fi
    do_up ;;
  fresh)
    APK="${2:?APK}"; PKG="${3:?package}"; LOGF="${4:-${EMU_LOG:-}}"
    do_fresh ;;
  net)
    FIX=""; if [ "${2:-}" = "--fix" ]; then FIX=1; shift; fi
    LOGF="${2:-${EMU_LOG:-}}"; APK="${3:-}"; PKG="${4:-}"
    if net_ok; then log "emu net: ok"; exit 0; fi
    if ! running; then why="no emulator"
    elif "$ADB" shell ping -c1 -W3 8.8.8.8 >/dev/null 2>&1; then why="name lookup broken (ping by number works)"
    else why="no network"; fi
    if [ -z "$FIX" ]; then log "emu net: $why: run emu.sh net --fix <LOG>"; exit 1; fi
    if [ -z "$APK" ]; then
      line=$(last_fresh "$LOGF")
      APK=$(printf '%s' "$line" | sed -nE 's/.*\(apk (.*)\) \([0-9]+s\)$/\1/p')
      PKG=$(printf '%s' "$line" | sed -nE 's/.*, cleared ([^ ]+).*/\1/p')
    fi
    [ -n "$APK" ] && [ -n "$PKG" ] || { log "emu net: $why; --fix needs the APK and package (none in the log): emu.sh net --fix LOG APK PKG"; exit 1; }
    AVD=$(last_avd "$LOGF")
    log "emu net: $why: fixing (down, up, fresh)"
    do_down; do_up; do_fresh
    if net_ok; then log "emu net: ok after the fix"; exit 0; fi
    log "emu net: still broken after the fix"; exit 1 ;;
  down)
    LOGF="${2:-${EMU_LOG:-}}"
    do_down ;;
  *) sed -n '2,13p' "$0"; exit 2 ;;
esac
