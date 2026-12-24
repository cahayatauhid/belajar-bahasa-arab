"""Membaca satu video (index.py + narasi.md) dan menghitung waktunya.

Ada dua cara mengatur waktu, ditentukan oleh bentuk baris ucapan di narasi.md:

- Berjam ("- [4.1] teks"): tiap ucapan mulai pada waktu adegan tertentu. Kalau
  ucapan sebelumnya belum selesai, jam adegan berhenti sampai suara selesai.
  Cocok untuk video panjang bertempo tenang. Contoh: video/06a-irab.
- Mengalir ("- [nama] teks"): ucapan disambung tanpa henti, dan gambar mengikuti
  suara. Tiap ucapan punya nama; index.py menanyakan kapan ucapan itu mulai.
  Cocok untuk video pendek bertempo cepat.
"""
import importlib.util
import re
from collections import namedtuple
from pathlib import Path

from gambar import FPS

GAP = .4     # berjam: jeda setelah satu ucapan selesai sebelum ucapan berikutnya boleh mulai
FADE = .55   # berjam: sisa waktu adegan untuk memudar; baru dijalankan setelah suara selesai
MAX_SCENE = 200  # detik; adegan yang lebih panjang dianggap salah hitung

TAKE_KINDS = ('rekaman', 'kalimat', 'istilah')
TAKE_HEADER = ['Kunci', 'Jenis', 'Ejaan untuk mesin suara', 'Harus terdengar']

# Potongan bahasa Arab: kind = salah satu TAKE_KINDS; spellings = daftar ejaan
# yang dicoba mesin suara; expect = teks yang harus dikenali kembali.
Take = namedtuple('Take', 'kind spellings expect')

TOKEN = re.compile(r'\((\d+(?:\.\d+)?)\)|\{(\w+)\}')
OVERRIDE = re.compile(r'\{([^{}|]+)\|([^{}|]+)\}')


def load_lesson(lesson):
    """Modul index.py sebuah video. Wajib berisi SIZE dan SCENES."""
    spec = importlib.util.spec_from_file_location('index', Path(lesson) / 'index.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def parse_cue(body, where):
    """Urai satu baris ucapan menjadi bagian-bagian.

    'Teks. (0.25) {kunci} Kata {layar|suara}.' ->
    [('say', teks untuk suara, teks untuk layar) | ('pause', detik) | ('take', kunci)]

    {layar|suara}: tulisan di layar berbeda dari ejaan yang dibacakan mesin suara.
    *kata*: kata kunci, berwarna emas di layar.
    """
    parts = []
    pos = 0

    def say(chunk):
        chunk = chunk.strip()
        if not chunk:
            return
        spoken = OVERRIDE.sub(lambda m: m.group(2), chunk).replace('*', '')
        # tulisan pengganti tetap satu potong di layar: spasinya dijadikan spasi tak-putus
        shown = OVERRIDE.sub(lambda m: m.group(1).replace(' ', '\u00a0'), chunk)
        if re.search(r'[(){}\[\]|]', spoken + shown):
            raise ValueError(f'{where}: kurung tidak dikenali dalam "{chunk}"')
        if shown.count('*') % 2:
            raise ValueError(f'{where}: tanda * tidak berpasangan dalam "{chunk}"')
        parts.append(('say', spoken, shown))

    for m in TOKEN.finditer(body):
        say(body[pos:m.start()])
        parts.append(('pause', float(m.group(1))) if m.group(1) else ('take', m.group(2)))
        pos = m.end()
    say(body[pos:])
    if not parts:
        raise ValueError(f'{where}: ucapan kosong')
    return parts


def read_narration(path):
    """Baca narasi.md -> (takes, scenes, mode).

    takes: {kunci: Take}. scenes: per adegan, daftar (waktu mulai atau nama, bagian-bagian).
    mode: 'berjam' atau 'mengalir'. Teks sebelum judul '## ' pertama dilewati.
    """
    takes = {}
    scenes = []
    section = None
    header_seen = False
    mode = None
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
            m = re.fullmatch(r'- \[(\d+(?:\.\d+)?|[a-z][a-z0-9_]*)\] (.+)', line)
            if not m:
                raise ValueError(f'{where}: baris ucapan harus berbentuk "- [detik] teks" atau "- [nama] teks"')
            timed = m.group(1)[0].isdigit()
            line_mode = 'berjam' if timed else 'mengalir'
            if mode is None:
                mode = line_mode
            elif mode != line_mode:
                raise ValueError(f'{where}: satu narasi tidak boleh mencampur "[detik]" dan "[nama]"')
            start = float(m.group(1)) if timed else m.group(1)
            if timed and scenes[-1] and start <= scenes[-1][-1][0]:
                raise ValueError(f'{where}: waktu mulai harus naik')
            if not timed and start in [c[0] for c in scenes[-1]]:
                raise ValueError(f'{where}: nama "{start}" dipakai dua kali dalam satu adegan')
            parts = parse_cue(m.group(2), where)
            for part in parts:
                if part[0] == 'take' and part[1] not in takes:
                    raise ValueError(f'{where}: potongan {{{part[1]}}} tidak ada di tabel')
            scenes[-1].append((start, parts))
    if mode is None:
        raise ValueError(f'{path}: tidak ada baris ucapan')
    return takes, scenes, mode


def scene_clock(starts, lengths, duration, tail):
    """Jam satu adegan berjam.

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


# ---- mengalir ----

PHRASE_WORDS = 4  # jumlah kata terbanyak dalam satu potongan teks di layar


def phrases(shown):
    """Pecah teks layar menjadi potongan pendek.

    Mengembalikan [(bobot waktu, [(kata, emas)])]. Bobot dihitung dari jumlah huruf,
    ditambah jeda untuk tanda baca di akhir potongan.
    """
    words = []
    gold = False
    for token in shown.split(' '):
        if not token:
            continue
        opens = token.startswith('*')
        closes = token.endswith('*') or re.search(r'\*[.,;:?!]+$', token) is not None
        if opens:
            gold = True
        words.append((token.replace('*', ''), gold))
        if closes:
            gold = False
    clauses = [[]]
    for w in words:
        clauses[-1].append(w)
        if w[0][-1] in '.,;:?!':
            clauses.append([])
    out = []
    for clause in clauses:
        if not clause:
            continue
        n = -(-len(clause) // PHRASE_WORDS)
        size = -(-len(clause) // n)
        for i in range(0, len(clause), size):
            chunk = clause[i:i + size]
            weight = sum(len(w) for w, _ in chunk) + 2
            last = chunk[-1][0][-1]
            weight += 6 if last in '.?!' else 3 if last in ',;:' else 0
            out.append((weight, chunk))
    return out


class Flow:
    """Waktu satu adegan mengalir, untuk fungsi gambar di index.py."""

    def __init__(self, data):
        self.dur = data['duration']
        self.cues = data['cues']
        self.captions = data['captions']

    def s(self, name):
        """Detik ucapan bernama itu mulai."""
        return self.cues[name][0]

    def e(self, name):
        """Detik ucapan bernama itu selesai."""
        return self.cues[name][1]

    def at(self, name, part):
        """Detik pada bagian tertentu sebuah ucapan; part 0 = awal, 1 = akhir."""
        a, b = self.cues[name]
        return a + (b - a) * part
