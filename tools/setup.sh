#!/bin/bash
# One-time setup in a fresh container: voice model + Python deps. Safe to re-run.
set -e
TTS=${TTS_DIR:-$HOME/tts}; mkdir -p "$TTS"
python3 -c "import kokoro_onnx, soundfile" 2>/dev/null || pip install -q --break-system-packages kokoro-onnx soundfile
command -v ffmpeg >/dev/null || (apt-get install -y -qq ffmpeg >/dev/null 2>&1 || pip install -q --break-system-packages static-ffmpeg && static_ffmpeg_paths)
U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s "$TTS/kokoro-v1.0.onnx" ] || curl -sSL -o "$TTS/kokoro-v1.0.onnx" $U/kokoro-v1.0.onnx
[ -s "$TTS/voices-v1.0.bin" ] || curl -sSL -o "$TTS/voices-v1.0.bin" $U/voices-v1.0.bin
echo "setup ok: $TTS"
