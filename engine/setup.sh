#!/usr/bin/env bash
# One-time setup in a fresh session: python deps + offline TTS voice (Kokoro, from GitHub releases).
set -e
cd "$(dirname "$0")"
pip install --break-system-packages -q kokoro-onnx soundfile numpy pillow 2>&1 | grep -v "WARNING: Running pip" || true
mkdir -p models
[ -s models/kokoro.onnx ] || curl -sfL -o models/kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
[ -s models/voices.bin ] || curl -sfL -o models/voices.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
which ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo "setup ok"
