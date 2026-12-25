#!/bin/sh
# Install what a Linux runner needs. Nothing here is for the Mac, which already has its own setup.
#
#   sh setup-env.sh system chalk podcast align voice rclone      any of these parts
#
# system   ffmpeg and the Liberation font (same letter widths as Arial)
# chalk    lesson renderer: npm packages and the headless browser
# podcast  podcast renderer: npm packages and Pillow
# align    faster-whisper, in ~/.venvs/align
# voice    Kokoro and Chatterbox Turbo on the CPU, in ~/.venvs/voice (needs uv)
# rclone   for tools/ci/r2.sh
set -eu
[ "$(uname -s)" = Linux ] || { echo "x  setup-env.sh is for a Linux runner" >&2; exit 1; }
HERE=$(cd "$(dirname "$0")" && pwd); TOOLS=$(dirname "$HERE")
SUDO=""; [ "$(id -u)" = 0 ] || SUDO=sudo
apt() { [ -n "${APT_READY:-}" ] || { $SUDO apt-get update -qq; APT_READY=1; }; $SUDO apt-get install -y -qq "$@" >/dev/null; }
[ $# -gt 0 ] || { sed -n '4,11p' "$0"; exit 1; }
for part in "$@"; do
  echo "== $part"
  case "$part" in
    system)  apt ffmpeg fonts-liberation; ffmpeg -version | head -1 ;;
    rclone)  apt rclone; rclone version | head -1 ;;
    chalk)   cd "$TOOLS/render/chalk"; npm ci --no-audit --no-fund --loglevel=error
             node node_modules/playwright-core/cli.js install --with-deps chromium-headless-shell >/dev/null ;;
    podcast) cd "$TOOLS/render/podcast"; npm ci --no-audit --no-fund --loglevel=error
             python3 -m pip install --quiet --break-system-packages --disable-pip-version-check pillow==13.0.0 ;;
    align)   python3 -m venv "$HOME/.venvs/align"
             "$HOME/.venvs/align/bin/python" -m pip install --quiet --disable-pip-version-check -r "$HERE/requirements-align.txt" ;;
    voice)   uv venv --quiet --python 3.11 "$HOME/.venvs/voice"
             uv pip install --quiet --python "$HOME/.venvs/voice/bin/python" --index-url https://download.pytorch.org/whl/cpu torch==2.6.0 torchaudio==2.6.0
             uv pip install --quiet --python "$HOME/.venvs/voice/bin/python" -r "$HERE/requirements-voice.txt" ;;
    *) echo "x  no such part: $part" >&2; exit 1 ;;
  esac
done
