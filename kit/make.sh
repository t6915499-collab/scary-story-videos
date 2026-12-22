#!/bin/bash
# kit/make.sh setup | preview EPISODE.py | render EPISODE.py OUT.mp4     (run from the repository's top folder)
set -e; export PYTHONPATH=kit; mkdir -p build
case $1 in
setup) pip install --break-system-packages -q kokoro-onnx soundfile cairocffi opencv-python-headless scipy 2>&1 | grep -i error || true
  B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  [ -s build/k.onnx ] || curl -fsSL -o build/k.onnx $B/kokoro-v1.0.int8.onnx; [ -s build/voices.bin ] || curl -fsSL -o build/voices.bin $B/voices-v1.0.bin; echo ready;;
preview) python3 kit/voice.py "$2"; python3 kit/film.py "$2" $(python3 -c "
import json;j=json.load(open('build/t.json'));L=j['lines'];x=[round((q['a']+q['b'])/2,2) for q in L][:17]+[j['dur']-1.5];print(*x)"); echo "look at build/sheet.jpg";;
render) python3 kit/sound.py "$2"; python3 kit/film.py "$2"
  ffmpeg -y -loglevel error -i build/pic.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
  ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height -of csv "$3";;
esac
