#!/bin/sh
# Buat suara, video, dan lembar contoh frame untuk satu folder video.
# Pemakaian: _build/video/buat.sh 02a-kisah-nahwu [folder lembar contoh]
set -e
cd "$(dirname "$0")/../.."
V=video/$1
docker run --rm -v "$PWD:/data" cahaya-tauhid-video python video/_template/suara.py "$V" 2>&1 \
  | grep -v "csrc\|sample_rate\|^$\|cpuid" | grep -v "^ucapan 1.0\|^ucapan 0.9" || true
test -f "$V/suara/maps.json"
docker run --rm -v "$PWD:/data" cahaya-tauhid-video python video/_template/render.py "$V" video
if [ -n "$2" ]; then
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V/index.mp4")
  ffmpeg -y -loglevel error -i "$V/index.mp4" -vf "fps=12/$D,scale=-1:640,tile=12x1" -frames:v 1 "$2/$1.png"
  echo "durasi $D"
fi
