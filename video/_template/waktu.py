"""Membaca satu pelajaran (index.py + narasi.md) dan menghitung jam adegan.

Jam adegan: tiap adegan punya waktu sendiri mulai dari 0. Tiap ucapan mulai
pada waktu adegan tertentu. Kalau ucapan sebelumnya belum selesai, jam adegan
berhenti di waktu itu sampai suara selesai, lalu jalan lagi.
"""
import importlib.util
import re
from collections import namedtuple
from pathlib import Path

from gambar import FPS

GAP = .4     # jeda setelah satu ucapan selesai sebelum ucapan berikutnya boleh mulai
FADE = .55   # sisa waktu adegan untuk memudar; baru dijalankan setelah suara selesai
MAX_SCENE = 200  # detik; adegan yang lebih panjang dianggap salah hitung

TAKE_KINDS = ('rekaman', 'kalimat', 'istilah')
TAKE_HEADER = ['Kunci', 'Jenis', 'Ejaan untuk mesin suara', 'Harus terdengar']

# Potongan bahasa Arab: kind = salah satu TAKE_KINDS; spellings = daftar ejaan
# yang dicoba mesin suara; expect = teks yang harus dikenali kembali.
Take = namedtuple('Take', 'kind spellings expect')

TOKEN = re.compile(r'\((\d+(?:\.\d+)?)\)|\{(\w+)\}')


def load_scenes(lesson):
    """Daftar Scene dari video/pelajaran-NN/index.py."""
    spec = importlib.util.spec_from_file_location('index', Path(lesson) / 'index.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SCENES


def parse_cue(body, where):
    """'Teks. (0.25) {kunci} Teks lagi.' -> [('say', teks) | ('pause', detik) | ('take', kunci)]"""
    parts = []
    pos = 0

    def say(chunk):
        chunk = chunk.strip()
        if not chunk:
            return
        if re.search(r'[(){}\[\]]', chunk):
            raise ValueError(f'{where}: kurung tidak dikenali dalam "{chunk}"')
        parts.append(('say', chunk))

    for m in TOKEN.finditer(body):
        say(body[pos:m.start()])
        parts.append(('pause', float(m.group(1))) if m.group(1) else ('take', m.group(2)))
        pos = m.end()
    say(body[pos:])
    if not parts:
        raise ValueError(f'{where}: ucapan kosong')
    return parts


def read_narration(path):
    """Baca narasi.md -> (takes, scenes).

    takes: {kunci: Take}. scenes: per adegan, daftar (waktu mulai, bagian-bagian ucapan).
    Teks sebelum judul '## ' pertama adalah keterangan untuk pembaca dan dilewati.
    """
    takes = {}
    scenes = []
    section = None
    header_seen = False
    for n, raw in enumerate(Path(path).read_text(encoding='utf-8').splitlines(), 1):
        line = raw.strip()
        where = f'{path}:{n}'
        if line.startswith('## '):
            title = line[3:]
            m = re.fullmatch(r'Adegan (\d+): .+', title)
            if title == 'Potongan bahasa Arab':
                section = 'takes'
            elif m:
                if int(m.group(1)) != len(scenes) + 1:
                    raise ValueError(f'{where}: nomor adegan harus {len(scenes) + 1}')
                scenes.append([])
                section = 'scene'
            else:
                raise ValueError(f'{where}: judul bagian tidak dikenali: "{title}"')
        elif not line or section is None:
            continue
        elif section == 'takes':
            if not (line.startswith('|') and line.endswith('|')):
                raise ValueError(f'{where}: bagian ini hanya boleh berisi tabel')
            cells = [x.strip() for x in line[1:-1].split('|')]
            if not header_seen:
                if cells != TAKE_HEADER:
                    raise ValueError(f'{where}: kepala tabel harus {TAKE_HEADER}')
                header_seen = True
            elif all(re.fullmatch(r':?-+:?', x) for x in cells):
                continue
            else:
                if len(cells) != 4:
                    raise ValueError(f'{where}: baris tabel harus 4 kolom')
                key, kind, spellings, expect = cells
                if kind not in TAKE_KINDS:
                    raise ValueError(f'{where}: jenis harus salah satu dari {TAKE_KINDS}')
                if key in takes:
                    raise ValueError(f'{where}: kunci "{key}" dipakai dua kali')
                takes[key] = Take(kind, [x.strip() for x in spellings.split(' / ')], expect)
        else:
            m = re.fullmatch(r'- \[(\d+(?:\.\d+)?)\] (.+)', line)
            if not m:
                raise ValueError(f'{where}: baris ucapan harus berbentuk "- [detik] teks"')
            start = float(m.group(1))
            if scenes[-1] and start <= scenes[-1][-1][0]:
                raise ValueError(f'{where}: waktu mulai harus naik')
            parts = parse_cue(m.group(2), where)
            for kind, value in parts:
                if kind == 'take' and value not in takes:
                    raise ValueError(f'{where}: potongan {{{value}}} tidak ada di tabel')
            scenes[-1].append((start, parts))
    return takes, scenes


def scene_clock(starts, lengths, duration, tail):
    """Jam satu adegan.

    starts: waktu adegan tiap ucapan mulai. lengths: panjang tiap ucapan (detik).
    Mengembalikan (waktu adegan untuk tiap frame, detik nyata tiap ucapan mulai).
    """
    c = 0      # waktu adegan
    r = 0      # waktu nyata sejak adegan mulai
    busy = 0   # waktu nyata sampai suara selesai
    i = 0
    frames = []
    spoken = []
    while c < duration - 1e-6:
        if i < len(starts) and c >= starts[i] - 1e-6 and r >= busy:
            spoken.append(r)
            busy = r + lengths[i] + GAP
            i += 1
        frames.append(round(c, 4))
        if i < len(starts):
            limit = starts[i]
        elif r < busy + tail:
            limit = duration - FADE
        else:
            limit = duration
        if c < limit - 1e-6:
            c = min(c + 1 / FPS, limit)
        r += 1 / FPS
        if r > MAX_SCENE:
            raise RuntimeError(f'adegan melewati {MAX_SCENE} detik; waktu adegan berhenti di {c}')
    if i < len(starts):
        raise RuntimeError(f'adegan berakhir di detik {duration} sebelum ucapan pada detik {starts[i]} mulai')
    return frames, spoken
