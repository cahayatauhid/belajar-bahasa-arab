#!/bin/sh
# Buat suara, video, dan lembar contoh frame untuk satu folder video.
# Pemakaian: _build/video/buat.sh 02a-kisah-nahwu [folder lembar contoh]
set -e
cd "$(dirname "$0")/../.."
V=video/$1
LOG=$(mktemp)
docker run --rm -v "$PWD:/data" cahaya-tauhid-video python video/_template/suara.py "$V" > "$LOG" 2>&1 || { tail -5 "$LOG"; exit 1; }
grep "^total" "$LOG"
docker run --rm -v "$PWD:/data" cahaya-tauhid-video python video/_template/render.py "$V" video
if [ -n "$2" ]; then
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "video/hasil/$1.mp4")
  ffmpeg -y -loglevel error -i "video/hasil/$1.mp4" -vf "fps=12/$D,scale=-1:640,tile=12x1" -frames:v 1 "$2/$1.png"
  echo "durasi $D"
fi
