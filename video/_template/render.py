"""Membuat gambar uji atau video dari satu pelajaran.

  python video/_template/render.py video/pelajaran-06 gambar 2:17 3:6.5
      gambar uji; tiap argumen = adegan:detik (adegan dihitung dari 1)
  python video/_template/render.py video/pelajaran-06 video
      video lengkap dari suara/narr.flac dan suara/maps.json
"""
import json
import subprocess
import sys
from pathlib import Path

from gambar import FPS, H, W, frame
from waktu import load_scenes


def stills(lesson, scenes, specs):
    for spec in specs:
        n, t = spec.split(':')
        out = lesson / f'gambar-{n}-{t}.png'
        frame(scenes[int(n) - 1], float(t)).write_to_png(str(out))
        print(out)


def video(lesson, scenes):
    maps = json.loads((lesson / 'suara/maps.json').read_text())
    if len(maps) != len(scenes):
        raise SystemExit(f'maps.json berisi {len(maps)} adegan, index.py berisi {len(scenes)}')
    out = lesson / 'index.mp4'
    tmp = lesson / 'index.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error',
           '-f', 'rawvideo', '-pix_fmt', 'bgr0', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', str(lesson / 'suara/narr.flac'),
           '-map', '0:v', '-map', '1:a',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv',
           '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
           '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k',
           '-movflags', '+faststart', str(tmp)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for scene, times in zip(scenes, maps):
        last = None
        for t in times:
            if t != last:  # jam adegan sedang berhenti: frame yang sama dikirim ulang
                s = frame(scene, t)  # s harus tetap hidup selama datanya disalin
                buf = bytes(s.get_data())
                last = t
            p.stdin.write(buf)
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit(f'ffmpeg gagal dengan kode {p.returncode}')
    tmp.rename(out)
    print(out)


if __name__ == '__main__':
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    lesson = Path(sys.argv[1])
    command = sys.argv[2]
    scenes = load_scenes(lesson)
    if command == 'gambar' and len(sys.argv) > 3:
        stills(lesson, scenes, sys.argv[3:])
    elif command == 'video' and len(sys.argv) == 3:
        video(lesson, scenes)
    else:
        raise SystemExit(__doc__)
