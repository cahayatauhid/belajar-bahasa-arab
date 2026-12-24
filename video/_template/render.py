"""Membuat gambar uji atau video dari satu folder video.

  python video/_template/render.py video/06a-irab gambar 2:17 3:6.5
      gambar uji; tiap argumen = adegan:detik (adegan dihitung dari 1)
  python video/_template/render.py video/06a-irab video
      video lengkap dari suara/narr.flac dan suara/maps.json
"""
import json
import subprocess
import sys
from pathlib import Path

from gambar import FPS, canvas, frame
from waktu import Flow, load_lesson


def flowing_frame(lesson_mod, flows, n, t):
    """Satu frame adegan mengalir ke-n (dari 0) pada detik t, beserta teks layarnya."""
    import tegak
    s, c = canvas(lesson_mod.SIZE)
    lesson_mod.SCENES[n](c, t, flows[n])
    tegak.caption(c, flows[n], t)
    return s


def frames(lesson_mod, maps):
    """Hasilkan semua frame video secara berurutan."""
    if isinstance(maps, list):  # berjam: waktu adegan untuk tiap frame
        for scene, times in zip(lesson_mod.SCENES, maps):
            last = None
            for t in times:
                if t != last:  # jam adegan sedang berhenti: frame yang sama dikirim ulang
                    s = frame(scene, t, lesson_mod.SIZE)
                    last = t
                yield s
    else:  # mengalir: gambar mengikuti panjang suara
        flows = [Flow(d) for d in maps['scenes']]
        start = 0.0
        for n, flow in enumerate(flows):
            first = round(start * FPS)
            count = round((start + flow.dur) * FPS) - first
            for i in range(count):
                yield flowing_frame(lesson_mod, flows, n, (first + i) / FPS - start)
            start += flow.dur


def stills(lesson, lesson_mod, maps, specs):
    for spec in specs:
        n, t = spec.split(':')
        if isinstance(maps, list):
            s = frame(lesson_mod.SCENES[int(n) - 1], float(t), lesson_mod.SIZE)
        else:
            flows = [Flow(d) for d in maps['scenes']]
            s = flowing_frame(lesson_mod, flows, int(n) - 1, float(t))
        out = lesson / f'gambar-{n}-{t}.png'
        s.write_to_png(str(out))
        print(out)


def video(lesson, lesson_mod, maps):
    scenes = maps if isinstance(maps, list) else maps['scenes']
    if len(scenes) != len(lesson_mod.SCENES):
        raise SystemExit(f'maps.json berisi {len(scenes)} adegan, index.py berisi {len(lesson_mod.SCENES)}')
    w, h = lesson_mod.SIZE
    out = lesson.parent / 'hasil' / f'{lesson.name}.mp4'
    tmp = out.with_suffix('.tmp.mp4')
    out.parent.mkdir(exist_ok=True)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error',
           '-f', 'rawvideo', '-pix_fmt', 'bgr0', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-',
           '-i', str(lesson / 'suara/narr.flac'),
           '-map', '0:v', '-map', '1:a',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv',
           '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
           '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '160k',
           '-movflags', '+faststart', str(tmp)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for s in frames(lesson_mod, maps):  # s harus tetap hidup selama datanya disalin
        p.stdin.write(bytes(s.get_data()))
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
    lesson_mod = load_lesson(lesson)
    maps = json.loads((lesson / 'suara/maps.json').read_text())
    if command == 'gambar' and len(sys.argv) > 3:
        stills(lesson, lesson_mod, maps, sys.argv[3:])
    elif command == 'video' and len(sys.argv) == 3:
        video(lesson, lesson_mod, maps)
    else:
        raise SystemExit(__doc__)
