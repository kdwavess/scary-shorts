#!/bin/sh
# Installs the tools and the narration voice (about 350 MB) into ./build
set -e
cd "$(dirname "$0")"; mkdir -p build
pip install -q -r requirements.txt
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s build/kokoro.onnx ] || curl -fsSL -o build/kokoro.onnx $B/kokoro-v1.0.onnx
[ -s build/voices.bin ] || curl -fsSL -o build/voices.bin $B/voices-v1.0.bin
