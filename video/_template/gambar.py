"""Menggambar frame video: font, teks Latin dan Arab, bentuk dasar, dan gerak.

Dipakai oleh video/pelajaran-NN/index.py. Tidak ada isi pelajaran di sini.
"""
import io
import math
from collections import namedtuple
from pathlib import Path

import cairocffi as cairo
import uharfbuzz as hb
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

W, H, FPS = 1920, 1080, 30  # W, H: ukuran video mendatar; video tegak memakai tegak.py

# Palette brand Cahaya Tauhid
BG = (0xFD / 255, 0xFB / 255, 0xF6 / 255)
NAVY = (0x20 / 255, 0x35 / 255, 0x43 / 255)
GOLD = (0xD1 / 255, 0x8C / 255, 0x1C / 255)
MUTED = (.36, .41, .45)

HERE = Path(__file__).parent

# Satu adegan: fungsi gambar(c, t, durasi), durasi dalam detik, dan lama jeda
# setelah ucapan terakhir sebelum adegan mulai memudar.
Scene = namedtuple('Scene', 'draw duration tail')


class Font:
    """Satu file font: bentuk tiap glyph dan penyusunan teks lewat HarfBuzz."""

    def __init__(self, path):
        f = TTFont(path)
        f.flavor = None  # woff2 dibuka menjadi sfnt biasa untuk HarfBuzz
        b = io.BytesIO()
        f.save(b)
        self.glyphs = f.getGlyphSet()
        self.order = f.getGlyphOrder()
        self.upm = f['head'].unitsPerEm
        self.hb = hb.Font(hb.Face(b.getvalue()))
        self.paths = {}
        self.shaped = {}

    def path(self, g):
        """Garis luar glyph sebagai daftar ('M'|'L'|'C'|'Z', koordinat)."""
        if g not in self.paths:
            pen = DecomposingRecordingPen(self.glyphs)
            self.glyphs[g].draw(pen)
            out = []
            for op, a in pen.value:
                if op == 'qCurveTo':
                    # kurva kuadratik (TrueType) diubah menjadi kubik untuk cairo
                    pts = list(a)
                    for i in range(len(pts) - 1):
                        c = pts[i]
                        if i == len(pts) - 2:
                            e = pts[i + 1]
                        else:
                            e = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
                        out.append(('C', ((cur[0] + 2 * c[0]) / 3, (cur[1] + 2 * c[1]) / 3,
                                          (e[0] + 2 * c[0]) / 3, (e[1] + 2 * c[1]) / 3, e[0], e[1])))
                        cur = e
                elif op == 'moveTo':
                    cur = a[0]
                    out.append(('M', cur))
                elif op == 'lineTo':
                    cur = a[0]
                    out.append(('L', cur))
                elif op == 'curveTo':
                    out.append(('C', (*a[0], *a[1], *a[2])))
                    cur = a[2]
                else:
                    out.append(('Z', ()))
            self.paths[g] = out
        return self.paths[g]

    def shape(self, text):
        """Susun teks: ([(glyph, x, y, indeks huruf asal)], lebar total), satuan font."""
        if text not in self.shaped:
            b = hb.Buffer()
            # satu cluster per huruf, agar harakat bisa dipisah dari huruf dasarnya
            b.cluster_level = hb.BufferClusterLevel.CHARACTERS
            b.add_str(text)
            b.guess_segment_properties()
            hb.shape(self.hb, b, {})
            x = 0
            r = []
            for i, p in zip(b.glyph_infos, b.glyph_positions):
                r.append((self.order[i.codepoint], x + p.x_offset, p.y_offset, i.cluster))
                x += p.x_advance
            self.shaped[text] = (r, x)
        return self.shaped[text]


AR = Font(HERE / 'fonts/AmiriQuran.ttf')
RG = Font(HERE / 'fonts/crimson-pro-latin-400-normal.woff2')
BD = Font(HERE / 'fonts/crimson-pro-latin-700-normal.woff2')
IT = Font(HERE / 'fonts/crimson-pro-latin-400-italic.woff2')
LOGO = cairo.ImageSurface.create_from_png(str(HERE / 'logo.png'))


# ---- gerak: semua mengembalikan nilai 0..1 ----

def ease(u):
    u = max(0, min(1, u))
    return u * u * (3 - 2 * u)


def R(t, a, d=.6):
    """Naik dari 0 ke 1, mulai detik a, selama d detik."""
    return ease((t - a) / d)


def IO(t, a, b, d=.5):
    """Muncul mulai detik a, hilang tepat di detik b."""
    return R(t, a, d) * (1 - R(t, b - d, d))


def mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def lerp(a, b, u):
    return a + (b - a) * u


# ---- menggambar ----

def glyph(c, f, g, x, y, sz, col, al):
    if al <= .004:
        return
    k = sz / f.upm
    c.save()
    c.translate(x, y)
    c.scale(k, -k)
    c.new_path()
    for op, a in f.path(g):
        if op == 'M':
            c.move_to(*a)
        elif op == 'L':
            c.line_to(*a)
        elif op == 'C':
            c.curve_to(*a)
        else:
            c.close_path()
    c.set_source_rgba(*col, al)
    c.fill()
    c.restore()


def width(f, t, sz):
    return f.shape(t)[1] * sz / f.upm


def text(c, s, x, y, sz, col=NAVY, al=1, f=RG, an=.5):
    """Teks Latin. s: string, atau potongan [(string, font, warna)]. an: 0 rata kiri, .5 tengah."""
    runs = [(q[0].replace("'", '\u2019'), *q[1:]) for q in (s if isinstance(s, list) else [(s, f, col)])]
    x -= sum(width(q[1], q[0], sz) for q in runs) * an
    for st, ff, co in runs:
        gs, w = ff.shape(st)
        for g, gx, gy, _ in gs:
            glyph(c, ff, g, x + gx * sz / ff.upm, y - gy * sz / ff.upm, sz, co, al)
        x += w * sz / ff.upm


def B(s):
    """Potongan teks tebal, untuk text() dan cap()."""
    return (s, BD, NAVY)


def N_(s):
    """Potongan teks biasa, untuk text() dan cap()."""
    return (s, RG, NAVY)


def rrect(c, x, y, w, h, r):
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def pill(c, s, x, y, al, solid, sz=44):
    """Label berbingkai. solid: latar navy; selain itu hanya garis tepi."""
    if al <= .004:
        return
    w = width(BD, s, sz) + 64
    h = 74
    rrect(c, x - w / 2, y - h / 2, w, h, 14)
    if solid:
        c.set_source_rgba(*NAVY, al)
        c.fill()
    else:
        c.set_source_rgba(*BG, al)
        c.fill_preserve()
        c.set_source_rgba(*NAVY, al)
        c.set_line_width(3.5)
        c.stroke()
    text(c, s, x, y + sz * .31, sz, BG if solid else NAVY, al, BD)


def cap(c, t, a, b, s, y=140, sz=66, f=RG):
    """Kalimat keterangan di bagian atas layar, tampil dari detik a sampai b."""
    al = IO(t, a, b, .45)
    if al > 0:
        text(c, s, W / 2, y + 14 * (1 - R(t, a, .45)), sz, al=al, f=f)


def trans(c, x, stem, suf, al, y=690):
    """Bacaan Latin di bawah kata Arab; akhirannya (penanda) berwarna emas."""
    if al > 0:
        text(c, [(stem, IT, MUTED), (suf, BD, GOLD)], x, y, 50, al=al)


def meaning(c, s, al, y=960):
    text(c, s, W / 2, y, 78, al=al, f=BD)


def ring(c, x, y, t, a):
    """Lingkaran emas yang melebar selama satu detik mulai detik a."""
    u = (t - a) / 1.0
    if 0 < u < 1:
        c.new_path()
        c.arc(x, y, 30 + 60 * ease(u), 0, 7)
        c.set_source_rgba(*GOLD, (1 - u) * .8)
        c.set_line_width(5)
        c.stroke()


def logo(c, x, y, s, al):
    c.save()
    c.translate(x - s / 2, y - s / 2)
    k = s / LOGO.get_width()
    c.scale(k, k)
    c.set_source_surface(LOGO)
    c.paint_with_alpha(al)
    c.restore()


# ---- kata Arab ----

TANWIN = '\u064b\u064c\u064d'


def word(t):
    """Pisahkan kata menjadi (huruf dasar, penanda, wawu, lebar).

    Penanda = tanwin beserta alifnya. Posisi glyph dihitung dari tepi kanan kata,
    sehingga penanda bisa diwarnai dan digerakkan sendiri.
    """
    gs, w = AR.shape(t)
    base = []
    sign = []
    waw = []
    ti = [i for i, ch in enumerate(t) if ch in TANWIN]
    for g, x, y, cl in gs:
        e = (g, x - w, y)
        if ti and cl == ti[0]:
            sign.append(e)
        elif ti and cl > ti[0]:
            (waw if t[cl] == 'و' else sign).append(e)
        else:
            base.append(e)
    return base, sign, waw, w


def gl(c, L, x, y, sz, col, al=1):
    """Gambar daftar glyph dari word(); x adalah tepi kanan kata."""
    for g, gx, gy in L:
        glyph(c, AR, g, x + gx * sz / AR.upm, y - gy * sz / AR.upm, sz, col, al)


def bw(t, sz):
    """Lebar huruf dasar saja, untuk menengahkan kata tanpa menghitung penandanya."""
    return -min(g[1] for g in word(t)[0]) * sz / AR.upm


def right(t, x, sz):
    """Tepi kanan kata t bila huruf dasarnya ditengahkan di x."""
    return x + bw(t, sz) / 2


def centre(L, x, y, sz):
    """Titik tengah daftar glyph L pada kata dengan tepi kanan x dan garis dasar y."""
    xs = []
    ys = []
    for g, gx, gy in L:
        for op, a in AR.path(g):
            xs += [gx + v for v in a[0::2]]
            ys += [gy + v for v in a[1::2]]
    k = sz / AR.upm
    return x + (min(xs) + max(xs)) / 2 * k, y - (min(ys) + max(ys)) / 2 * k


SHORT_MARKS = '\u064e\u064f\u0650\u0652'  # fathah, dhammah, kasrah, sukun


def sign_of(t, n):
    """Indeks huruf penanda pada kata ke-n (dari 0) dalam kalimat t.

    Penanda = tanwin beserta huruf sesudahnya, atau harakat terakhir kata.
    """
    parts = t.split(' ')
    start = sum(len(p) + 1 for p in parts[:n])
    w = parts[n]
    tanwin = [i for i, ch in enumerate(w) if ch in TANWIN]
    if tanwin:
        return set(range(start + tanwin[0], start + len(w)))
    if w[-1] in SHORT_MARKS:
        return {start + len(w) - 1}
    raise ValueError(f'kata "{w}" tidak berakhir dengan harakat')


def ar_line(c, t, x, y, sz, al=1, gold=(), col=NAVY):
    """Kalimat Arab utuh, ditengahkan di x. gold: indeks huruf yang berwarna emas."""
    gs, w = AR.shape(t)
    k = sz / AR.upm
    x0 = x - w * k / 2
    for g, gx, gy, cl in gs:
        glyph(c, AR, g, x0 + gx * k, y - gy * k, sz, GOLD if cl in gold else col, al)


def ar_width(t, sz):
    return AR.shape(t)[1] * sz / AR.upm


def ar_extent(t, sz):
    """Tinggi tinta kalimat Arab t: (di atas garis dasar, di bawah garis dasar), dalam piksel.

    Dihitung dari titik-titik garis bentuk, termasuk harakat.
    """
    hi = lo = 0
    for g, gx, gy, cl in AR.shape(t)[0]:
        for op, a in AR.path(g):
            for v in a[1::2]:
                hi = max(hi, gy + v)
                lo = min(lo, gy + v)
    return hi * sz / AR.upm, -lo * sz / AR.upm


def ar_words(c, t, x, y, sz, inks):
    """Kalimat Arab ditengahkan di x, dengan warna per kata.

    inks: satu (warna, alpha) untuk tiap kata, urut dari kata pertama.
    """
    gs, w = AR.shape(t)
    k = sz / AR.upm
    x0 = x - w * k / 2
    for g, gx, gy, cl in gs:
        if t[cl] == ' ':
            continue
        col, al = inks[t.count(' ', 0, cl)]
        glyph(c, AR, g, x0 + gx * k, y - gy * k, sz, col, al)


def ar_paint(c, t, x, y, sz, ink):
    """Kalimat Arab ditengahkan di x. ink(nomor kata, indeks huruf) -> (warna, alpha)."""
    gs, w = AR.shape(t)
    k = sz / AR.upm
    x0 = x - w * k / 2
    for g, gx, gy, cl in gs:
        if t[cl] == ' ':
            continue
        col, al = ink(t.count(' ', 0, cl), cl)
        glyph(c, AR, g, x0 + gx * k, y - gy * k, sz, col, al)


def canvas(size):
    """Kanvas kosong berwarna latar. size: (lebar, tinggi)."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, *size)
    c = cairo.Context(s)
    c.set_source_rgb(*BG)
    c.paint()
    return s, c


def frame(scene, t, size):
    """Gambar satu frame adegan berjam (Scene) pada detik t (waktu adegan)."""
    s, c = canvas(size)
    scene.draw(c, t, scene.duration)
    return s
