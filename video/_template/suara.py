"""Membuat suara narasi dan jam adegan dari narasi.md.

  python video/_template/suara.py video/06a-irab
      menulis suara/narr.flac dan suara/maps.json

Hasil mesin suara berbeda di setiap pembuatan. Sesudah perintah ini dijalankan,
suara/narr.flac dan suara/maps.json berganti sebagai satu pasangan, dan video
harus dibuat ulang.

Tiap ucapan dibuat beberapa kali, lalu didengarkan kembali oleh mesin pengenal
suara. Yang paling mirip dengan teksnya diambil. Kalau tidak ada yang mencapai
nilai minimal, pembuatan berhenti dengan pesan kesalahan.
"""
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
import sherpa_onnx
import soundfile as sf

from gambar import FPS
from waktu import load_lesson, phrases, read_narration, scene_clock

MODELS = Path(__file__).resolve().parents[2] / '_build/video/models'
TTS_DIR = MODELS / 'sherpa-onnx-supertonic-3-tts-int8-2026-05-11'
ASR_DIR = MODELS / 'sherpa-onnx-whisper-turbo'
# Ucapan yang sudah lolos disimpan di sini, agar perubahan satu baris narasi
# tidak mengubah suara baris lain. Hapus foldernya untuk membuat ulang semuanya.
CACHE = MODELS.parent / 'cache'

VOICE = 7  # nomor suara pada model Supertonic 3

# Nilai kemiripan minimal (0..1) antara yang terdengar dan yang seharusnya.
MIN_SCORE = {'kalimat': .85, 'istilah': .85, 'ucapan': .80}

# Mode mengalir (video tegak): kecepatan mesin suara dan hening minimal sesudah tanda baca.
# Mesin suara tidak menjeda dengan tetap, jadi tiap kalimat dibuat sendiri-sendiri
# lalu disambung dengan hening sepanjang ini.
FLOW_SPEED = .87
GAP = {'.': .55, '?': .55, '!': .55, ':': .35, ',': .28}
TAKE_GAP = .35     # hening minimal sesudah potongan bahasa Arab
BREAK = re.compile(r'(?<=[.?!:]) |(?<=[.?!:]\*) ')

_tts = None
_asr = {}


def tts():
    global _tts
    if _tts is None:
        if not TTS_DIR.is_dir():
            raise SystemExit(f'model suara tidak ada di {TTS_DIR}; lihat video/README.md')
        d = str(TTS_DIR) + '/'
        _tts = sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
            supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(
                duration_predictor=d + 'duration_predictor.int8.onnx',
                text_encoder=d + 'text_encoder.int8.onnx',
                vector_estimator=d + 'vector_estimator.int8.onnx',
                vocoder=d + 'vocoder.int8.onnx',
                tts_json=d + 'tts.json',
                unicode_indexer=d + 'unicode_indexer.bin',
                voice_style=d + 'voice.bin'),
            num_threads=2)))
    return _tts


def sample_rate():
    return tts().sample_rate


def say(text, lang, speed):
    """Ucapkan teks dengan mesin suara. lang: 'id' atau 'ar'."""
    g = sherpa_onnx.GenerationConfig()
    g.sid = VOICE
    g.speed = speed
    g.num_steps = 16
    g.extra = {'lang': lang}
    return np.array(tts().generate(text, g).samples, dtype=np.float32)


def hear(x, lang):
    """Tulisan yang dikenali mesin pengenal suara dari suara x."""
    if lang not in _asr:
        if not ASR_DIR.is_dir():
            raise SystemExit(f'model pengenal suara tidak ada di {ASR_DIR}; lihat video/README.md')
        a = str(ASR_DIR) + '/turbo-'
        _asr[lang] = sherpa_onnx.OfflineRecognizer.from_whisper(
            encoder=a + 'encoder.int8.onnx', decoder=a + 'decoder.int8.onnx', tokens=a + 'tokens.txt',
            language=lang, num_threads=2, tail_paddings=800)
    sr = sample_rate()
    st = _asr[lang].create_stream()
    st.accept_waveform(sr, np.concatenate([np.zeros(sr // 4, np.float32), x, np.zeros(sr // 2, np.float32)]))
    _asr[lang].decode_stream(st)
    return st.result.text


def similar(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def latin(t):
    """Huruf Latin saja, dengan ejaan yang disamakan (dh = d, ei/ey/ay = ai)."""
    t = t.lower().replace('dh', 'd').replace('ei', 'ai').replace('ey', 'ai').replace('ay', 'ai')
    return re.sub('[^a-z]', '', t)


def arabic(t):
    """Huruf Arab saja, tanpa harakat; ejaan yang berbunyi sama disamakan."""
    t = re.sub('[^\u0621-\u064a]', '', t)
    return t.replace('أ', 'ا').replace('إ', 'ا').replace('ة', 'ه')


def words(t):
    return re.sub('[^a-z0-9 ]', '', t.lower())


def require(kind, label, best, heard):
    if best is None or best[0] < MIN_SCORE[kind]:
        raise SystemExit(f'{kind} "{label}": tidak ada hasil dengan nilai minimal {MIN_SCORE[kind]}. '
                         f'Terdengar: {heard}')
    print(kind, round(best[0], 2), '|', label, '|', best[1], flush=True)
    return best[2]


def cached(kind, text, make):
    """Ambil ucapan dari simpanan; kalau belum ada, buat lalu simpan."""
    name = hashlib.sha1(f'{kind}|{VOICE}|{text}'.encode()).hexdigest()
    path = CACHE / f'{name}.npy'
    if path.exists():
        return np.load(path)
    x = make()
    CACHE.mkdir(parents=True, exist_ok=True)
    np.save(path, x)
    return x


def make_sentence(key, take):
    """Kalimat Arab: tiap ejaan dicoba 4 kali; akhir kalimat harus terdengar tepat."""
    best = None
    heard = []
    for spelling in take.spellings:
        for _ in range(4):
            x = say(spelling + '.', 'ar', .88)
            h = hear(x, 'id')
            heard.append(h)
            score = similar(latin(h), take.expect)
            if latin(h).endswith(take.expect[-2:]) and (best is None or score > best[0]):
                best = (score, h, x)
    return require('kalimat', key, best, heard)


def make_term(key, take):
    """Istilah Arab: dicoba sampai 6 kali, berhenti begitu terdengar tepat."""
    if len(take.spellings) != 1:
        raise SystemExit(f'istilah "{key}" harus punya tepat satu ejaan')
    best = None
    heard = []
    for _ in range(6):
        x = say(take.spellings[0] + '.', 'ar', .92)
        h = hear(x, 'ar')
        heard.append(h)
        score = similar(arabic(h), arabic(take.expect))
        if best is None or score > best[0]:
            best = (score, h, x)
        if score > .99:
            break
    return require('istilah', key, best, heard)


def unloop(h):
    """Buang ulangan yang terpotong di akhir hasil pengenal suara.

    Pada ucapan pendek (sekitar 2 detik) pengenal suara kadang menulis kalimat
    yang sama dua kali atau lebih, dan ulangan terakhir selalu terpotong di tengah. Suaranya
    sendiri tidak berulang: panjangnya sesuai dengan satu kali ucapan. Ulangan
    yang utuh tidak dibuang, sehingga suara yang benar-benar berulang tetap gagal.
    """
    for m in re.finditer(r'[.?!] ', h):
        first = h[:m.end() - 1]
        rest = h[m.end():]
        while rest.startswith(first + ' '):
            rest = rest[len(first) + 1:]
        if rest and len(rest) < len(first) and first.startswith(rest):
            return first
    return h


def make_line(text, shown):
    """Ucapan bahasa Indonesia: dicoba sampai 3 kali.

    shown: tulisan di layar. Pengenal suara menulis bilangan dengan angka, jadi
    hasilnya dibandingkan dengan teks yang dibacakan dan dengan tulisan di layar.
    """
    best = None
    heard = []
    for _ in range(3):
        x = say(text, 'id', .97)
        h = unloop(hear(x, 'id'))
        heard.append(h)
        score = max(similar(words(h), words(text)), similar(words(h), words(shown)))
        if best is None or score > best[0]:
            best = (score, h, x)
        if score > .97:
            break
    return require('ucapan', text, best, heard)


def fragments(spoken, shown):
    """Pecah satu ucapan di tiap titik, tanda tanya, tanda seru, dan titik dua.

    Mengembalikan [(teks yang dibacakan, tulisan di layar)].
    """
    a = BREAK.split(spoken.strip())
    b = BREAK.split(shown.strip())
    if len(a) != len(b):
        raise SystemExit(f'"{shown}": jumlah kalimat pada tulisan layar ({len(b)}) berbeda dari yang dibacakan ({len(a)})')
    for x in b:
        if x.count('*') % 2:
            raise SystemExit(f'"{shown}": tanda * tidak boleh melewati batas kalimat')
    return list(zip(a, b))


def quiet(x, sr, least):
    """Hening di dalam x (bukan di ujungnya) yang panjangnya minimal least detik: [(mulai, selesai)] dalam sampel."""
    e = np.convolve(np.abs(x), np.ones(441) / 441, 'same') < .008
    edge = np.flatnonzero(np.diff(np.concatenate([[0], e.view(np.int8), [0]])))
    return [(i, j) for i, j in zip(edge[::2], edge[1::2]) if i > 0 and j < len(x) - 3100 and j - i >= least * sr]


def widen_commas(x, text, sr):
    """Panjangkan jeda koma yang sudah dibuat mesin suara menjadi GAP[','].

    Hanya hening 0,1 detik atau lebih yang dipanjangkan (hening di dalam kata lebih pendek
    dari itu), paling banyak sejumlah koma dalam teks.
    """
    n = len(re.findall(r',(?= )', text))
    runs = sorted(quiet(x, sr, .1), key=lambda r: r[0] - r[1])[:n]
    for i, j in sorted(runs, reverse=True):
        add = int(GAP[','] * sr) - (j - i)
        if add > 0:
            m = (i + j) // 2
            x = np.concatenate([x[:m], np.zeros(add, np.float32), x[m:]])
    return x


def flow_line(spoken, shown, sr):
    """Satu ucapan mode mengalir: [(suara, tulisan layar, hening minimal sesudahnya)], satu per kalimat.

    Kalimat yang belum tersimpan dibuat sampai 3 kali; pemeriksaan dilakukan atas seluruh ucapan.
    """
    parts = fragments(spoken, shown)

    def path(f):
        return CACHE / (hashlib.sha1(f'alir|{VOICE}|{FLOW_SPEED}|{f}'.encode()).hexdigest() + '.npy')

    have = {f: np.load(path(f)) for f, _ in parts if path(f).exists()}
    missing = sorted({f for f, _ in parts} - set(have))
    if missing:
        best = None
        heard = []
        hush = np.zeros(int(.3 * sr), np.float32)
        for _ in range(3):
            new = {f: trim(say(f, 'id', FLOW_SPEED)) for f in missing}
            whole = np.concatenate([y for f, _ in parts for y in ((have | new)[f], hush)])
            h = unloop(hear(whole, 'id'))
            heard.append(h)
            score = max(similar(words(h), words(spoken)), similar(words(h), words(shown.replace('*', ''))))
            if best is None or score > best[0]:
                best = (score, h, new)
            if score > .97:
                break
        new = require('ucapan', spoken, best, heard)
        CACHE.mkdir(parents=True, exist_ok=True)
        for f, x in new.items():
            np.save(path(f), x)
        have |= new
    return [(widen_commas(have[f], f, sr), g, GAP.get(g.replace('*', '')[-1], 0)) for f, g in parts]


def trim(x):
    """Buang hening di awal dan akhir, redupkan ujungnya, samakan kekerasan suara."""
    e = np.convolve(np.abs(x), np.ones(441) / 441, 'same')
    i = np.where(e > .006)[0]
    x = x[max(0, i[0] - 900):i[-1] + 3000].copy()
    x[-1500:] *= np.linspace(1, 0, 1500)
    return x / max(1e-6, np.sqrt((x[np.abs(x) > .01] ** 2).mean())) * .11


def load_recording(path, sr):
    x, file_sr = sf.read(str(path), dtype='float32')
    if file_sr != sr:
        raise SystemExit(f'{path}: {file_sr} Hz, mesin suara menggunakan {sr} Hz')
    return x


def build(lesson):
    lesson = Path(lesson)
    scenes = load_lesson(lesson).SCENES
    takes, narration, mode = read_narration(lesson / 'narasi.md')
    if len(narration) != len(scenes):
        raise SystemExit(f'narasi.md berisi {len(narration)} adegan, index.py berisi {len(scenes)}')
    sr = sample_rate()

    audio = {}
    for kind, make in (('rekaman', None), ('kalimat', make_sentence), ('istilah', make_term)):
        for key, take in takes.items():
            if take.kind != kind:
                continue
            if kind == 'rekaman':
                audio[key] = load_recording(lesson / f'suara/takes/{key}.flac', sr)
            else:
                text = ' / '.join(take.spellings) + ' = ' + take.expect
                audio[key] = cached(kind, text, lambda: make(key, take))

    def sound(part):
        if part[0] == 'pause':
            return np.zeros(int(part[1] * sr), np.float32)
        if part[0] == 'take':
            return trim(audio[part[1]])
        return trim(cached('ucapan', part[1], lambda: make_line(part[1], part[2].replace('*', ''))))

    if mode == 'berjam':
        maps, out = build_clocked(scenes, narration, sound, sr)
    else:
        maps, out = build_flowing(narration, takes, audio, sr)
    sf.write(str(lesson / 'suara/narr.flac'), out, sr, subtype='PCM_16')
    (lesson / 'suara/maps.json').write_text(json.dumps(maps, ensure_ascii=False))
    print('total', round(len(out) / sr, 2), 'detik')


def build_clocked(scenes, narration, sound, sr):
    """Berjam: maps = waktu adegan untuk tiap frame, per adegan."""
    maps = []
    track = []
    base = 0
    for n, (scene, cues) in enumerate(zip(scenes, narration), 1):
        spoken = [np.concatenate([sound(p) for p in parts]) for _, parts in cues]
        frames, starts = scene_clock([c[0] for c in cues], [len(x) / sr for x in spoken],
                                     scene.duration, scene.tail)
        track += [(base + r, x) for r, x in zip(starts, spoken)]
        maps.append(frames)
        print('adegan', n, round(len(frames) / FPS, 1), 'detik', flush=True)
        base += len(frames) / FPS
    out = np.zeros(int(base * sr) + sr // 10, np.float32)
    for t, x in track:
        i = int(t * sr)
        out[i:i + len(x)] += x[:len(out) - i]
    return maps, out[:int(base * sr)]


def build_flowing(narration, takes, audio, sr):
    """Mengalir: ucapan disambung; maps mencatat waktu tiap ucapan dan tiap potongan teks layar.

    Di antara dua potongan suara selalu ada hening minimal menurut tanda baca penutup
    potongan sebelumnya (GAP). Jeda yang tertulis di narasi.md dihitung ke dalamnya.
    """
    data = []
    pieces = []
    need = 0.0     # hening minimal sebelum suara berikutnya
    for n, cues in enumerate(narration, 1):
        t = 0.0
        named = {}
        captions = []
        for name, parts in cues:
            start = t
            for part in parts:
                if part[0] == 'pause':
                    pieces.append(np.zeros(int(part[1] * sr), np.float32))
                    t += len(pieces[-1]) / sr
                    need -= part[1]
                    continue
                if part[0] == 'take':
                    items = [(trim(audio[part[1]]), None, TAKE_GAP)]
                else:
                    items = flow_line(part[1], part[2], sr)
                for x, shown, after in items:
                    if need > 0:
                        pieces.append(np.zeros(int(need * sr), np.float32))
                        t += len(pieces[-1]) / sr
                    length = len(x) / sr
                    if shown is None:
                        captions.append({'a': round(t, 3), 'b': round(t + length, 3), 'ar': takes[part[1]].spellings[0]})
                    else:
                        chunks = phrases(shown)
                        total = sum(w for w, _ in chunks)
                        at = t
                        for weight, chunk in chunks:
                            share = length * weight / total
                            captions.append({'a': round(at, 3), 'b': round(at + share, 3), 'words': chunk})
                            at += share
                    pieces.append(x)
                    t += length
                    need = after
            named[name] = [round(start, 3), round(t, 3)]
        data.append({'duration': round(t, 3), 'cues': named, 'captions': captions})
        print('adegan', n, round(t, 1), 'detik', flush=True)
    return {'mode': 'mengalir', 'scenes': data}, np.concatenate(pieces)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    build(sys.argv[1])
