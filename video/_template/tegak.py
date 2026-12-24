"""Tata letak video tegak (ponsel): ukuran, teks layar yang mengikuti suara, dan
bentuk-bentuk yang digunakan berulang (judul, kalimat Arab, kuis, kartu penutup).

Bagian bawah dan sisi kanan layar tertutup tombol aplikasi (Shorts, Reels,
TikTok). Isi penting diletakkan di antara SAFE_TOP dan SAFE_BOTTOM.
"""
import re

from gambar import (AR, BD, BG, GOLD, IT, MUTED, NAVY, RG, R, ar_paint, ar_width, lerp, logo, mix,
                    pill, rrect, sign_of, text, width)

W, H = 1080, 1920
SIZE = (W, H)
SAFE_TOP = 200
SAFE_BOTTOM = 1500
CAPTION_Y = 1455   # garis dasar teks layar
CAPTION_SIZE = 84
CAPTION_WIDTH = 940
CAPTION_HOLD = .6  # teks layar bertahan selama jeda pendek sesudahnya
CAPTION_AR = 1.35  # huruf Arab di teks layar diperbesar agar seimbang dengan huruf Latin

SITE = 'cahayatauhid.github.io/belajar-bahasa-arab'
CREDIT = 'Animasi: Claude Code  \u00b7  Suara: Supertonic 3 (suara mesin)'
ARABIC = re.compile('[\u0600-\u06ff]')
DIM = mix(NAVY, BG, .72)


def caption(c, flow, t):
    """Potongan teks yang sedang diucapkan pada detik t."""
    current = None
    for cap in flow.captions:
        if cap['a'] <= t:
            current = cap
    if current is None or t > current['b'] + CAPTION_HOLD:
        return
    al = R(t, current['a'], .12)
    y = CAPTION_Y + 10 * (1 - al)
    if 'ar' in current:
        ar_paint(c, current['ar'], W / 2, y, 120, lambda w, cl: (NAVY, al))
        return
    runs = []
    words = current['words']
    for i, (word, gold) in enumerate(words):
        word = word.replace('\u00a0', ' ')
        if ARABIC.search(word):
            punct = re.search(r'[.,;:?!]+$', word)
            core = word[:punct.start()] if punct else word
            runs.append((core, AR, GOLD if gold else NAVY, CAPTION_AR))
            if punct:
                runs.append((punct.group(), BD, NAVY, 1))
            if i < len(words) - 1:
                runs.append((' ', BD, NAVY, 1))
        else:
            runs.append((word if i == len(words) - 1 else word + ' ', BD, GOLD if gold else NAVY, 1))
    size = CAPTION_SIZE
    total = sum(width(f, s, size * k) for s, f, _, k in runs)
    if total > CAPTION_WIDTH:
        size *= CAPTION_WIDTH / total
        total = CAPTION_WIDTH
    x = W / 2 - total / 2
    for s, f, col, k in runs:
        text(c, s, x, y, size * k, col, al, f, an=0)
        x += width(f, s, size * k)


# ---- bentuk yang digunakan berulang ----

def fit(t, sz, limit=960):
    """Ukuran huruf agar kalimat Arab t tidak lebih lebar dari limit."""
    return min(sz, sz * limit / ar_width(t, sz))


def ar(c, t, y, sz, al=1, x=W / 2, limit=960, ink=None, col=NAVY):
    """Kalimat Arab ditengahkan, dikecilkan bila terlalu lebar.

    ink(nomor kata, indeks huruf) -> (warna, alpha); tanpa ink semua kata berwarna col.
    """
    ar_paint(c, t, x, y, fit(t, sz, limit), ink or (lambda w, cl: (col, al)))


def signs(t, marks, al=1, base=NAVY):
    """ink untuk ar(): penanda i'rab kata-kata tertentu berwarna emas.

    marks: {nomor kata: kadar emas 0..1}.
    """
    sets = {n: sign_of(t, n) for n in marks}
    return lambda w, cl: (mix(base, GOLD, marks[w]) if w in sets and cl in sets[w] else base, al)


def per_word(inks):
    """ink untuk ar(): satu (warna, alpha) per kata."""
    return lambda w, cl: inks[w]


def latin(c, s, y, sz, al=1, col=NAVY, f=RG, x=W / 2, limit=960, an=.5):
    """Teks Latin, dikecilkan bila lebih lebar dari limit."""
    runs = s if isinstance(s, list) else [(s, f, col)]
    total = sum(width(q[1], q[0], sz) for q in runs)
    if total > limit:
        sz *= limit / total
    text(c, runs, x, y, sz, al=al, an=an)


def head(c, s, al, y=290, sz=88):
    latin(c, s, y, sz, al, f=BD)


def note(c, s, y, al, sz=42, col=MUTED, x=W / 2):
    latin(c, s, y, sz, al, col, IT, x=x)


def panel(c, x, y, w, h, al, fill=NAVY, tint=1.0, r=22):
    """Kotak bersudut bulat. tint < 1 membuat isinya pucat."""
    if al <= .004:
        return
    rrect(c, x, y, w, h, r)
    c.set_source_rgba(*mix(BG, fill, tint), al)
    c.fill()


def frame_box(c, x, y, w, h, al, col=NAVY, lw=4, r=22, dash=False):
    if al <= .004:
        return
    rrect(c, x, y, w, h, r)
    c.set_source_rgba(*col, al)
    c.set_line_width(lw)
    if dash:
        c.set_dash([14, 12])
    c.stroke()
    c.set_dash([])


def tick(c, x, y, r, al):
    if al <= .004:
        return
    c.new_path()
    c.arc(x, y, r, 0, 7)
    c.set_source_rgba(*GOLD, al)
    c.fill()
    c.set_source_rgba(*BG, al)
    c.set_line_width(r * .22)
    c.move_to(x - r * .45, y + r * .02)
    c.line_to(x - r * .1, y + r * .38)
    c.line_to(x + r * .5, y - r * .35)
    c.stroke()


def cross(c, x, y, r, al):
    if al <= .004:
        return
    c.new_path()
    c.arc(x, y, r, 0, 7)
    c.set_source_rgba(*MUTED, al)
    c.fill()
    c.set_source_rgba(*BG, al)
    c.set_line_width(r * .22)
    for dx in (-1, 1):
        c.move_to(x - r * .38 * dx, y - r * .38)
        c.line_to(x + r * .38 * dx, y + r * .38)
    c.stroke()


def quiz(c, t, ask, reveal, options, correct, y=820, out=None, arabic=False):
    """Tebak dulu, lalu dibuka. options: pilihan jawaban; correct: nomor yang benar.

    ask: detik pilihan muncul. reveal: detik jawaban dibuka. out: detik menghilang.
    """
    gone = 1 - R(t, out, .3) if out is not None else 1
    shown = R(t, reveal, .3)
    for i, label in enumerate(options):
        a = R(t, ask + i * .15, .3) * gone
        if a <= 0:
            continue
        oy = y + i * 190
        right = i == correct
        panel(c, 120, oy, 840, 150, a * lerp(1, 1 if right else .45, shown), NAVY, lerp(.08, 1 if right else .08, shown))
        frame_box(c, 120, oy, 840, 150, a * lerp(1, 1 if right else .35, shown))
        ink = mix(NAVY, BG, shown) if right else NAVY
        la = a * lerp(1, 1 if right else .45, shown)
        if arabic:
            ar(c, label, oy + 100, 96, la, x=490, limit=620, col=ink)
        else:
            latin(c, label, oy + 96, 62, la, ink, BD, limit=640)
        if right:
            tick(c, 880, oy + 75, 38, shown * gone)
        else:
            cross(c, 880, oy + 75, 38, shown * gone)


def closing(c, t, show, next_at, next_title):
    """Kartu penutup: logo, ajakan mengunduh, alamat situs, episode berikutnya, kredit.

    show: detik kartu mulai muncul. next_at: detik judul episode berikutnya muncul.
    """
    a = R(t, show, .5)
    logo(c, W / 2, 470, 380, a)
    text(c, 'Unduh bukunya, gratis', W / 2, 800, 80, al=R(t, show + .2, .5), f=BD)
    pill(c, SITE, W / 2, 920, R(t, show + .5, .5), True, 44)
    text(c, 'Textbook dan workbook Level 1, PDF', W / 2, 1020, 40, MUTED, R(t, show + .7, .5))
    n = R(t, next_at, .4)
    text(c, 'Berikutnya', W / 2, 1150, 40, MUTED, n, IT)
    latin(c, next_title, 1220, 58, n, f=BD)
    text(c, CREDIT, W / 2, 1590, 30, MUTED, a)
    text(c, 'Cahaya Tauhid  \u00b7  CC BY-SA 4.0', W / 2, 1640, 30, MUTED, a)


def word_rows(c, items, y, pitch=165, x=140, w=800):
    """Daftar kata Arab beserta keterangannya, satu baris per kata.

    items: (kata Arab, ink atau None, keterangan, warna keterangan, alpha, geser y).
    """
    for i, (word, ink, label, col, al, dy) in enumerate(items):
        if al <= .004:
            continue
        ry = y + i * pitch + dy
        panel(c, x, ry, w, pitch - 28, al, NAVY, .06)
        ar(c, word, ry + pitch * .56, pitch * .58, al, x=x + w - 190, limit=330, ink=ink)
        latin(c, label, ry + pitch * .52, pitch * .34, al, col, BD, x=x + 50, limit=w - 440, an=0)


def arrow(c, x, y, al, size=70, left=False, col=GOLD):
    """Panah mendatar berpusat di (x, y). Digambar sendiri: font tidak memuat tanda panah."""
    if al <= .004:
        return
    d = -1 if left else 1
    c.set_source_rgba(*col, al)
    c.set_line_width(size * .1)
    c.move_to(x - d * size / 2, y)
    c.line_to(x + d * size / 2, y)
    c.move_to(x + d * (size / 2 - size * .28), y - size * .24)
    c.line_to(x + d * size / 2, y)
    c.line_to(x + d * (size / 2 - size * .28), y + size * .24)
    c.stroke()


def unequal(c, x, y, al, size=80, col=GOLD):
    """Tanda tidak sama dengan, berpusat di (x, y)."""
    if al <= .004:
        return
    c.set_source_rgba(*col, al)
    c.set_line_width(size * .1)
    for dy in (-size * .15, size * .15):
        c.move_to(x - size / 2, y + dy)
        c.line_to(x + size / 2, y + dy)
    c.move_to(x - size * .2, y + size * .4)
    c.line_to(x + size * .2, y - size * .4)
    c.stroke()


# ---- papan: adegan disusun dari daftar unsur ----
#
# Tiap unsur muncul pada waktu `at` dan (bila ada) menghilang pada `until`.
# Bentuk waktu: angka = detik sejak awal adegan; 'nama' = awal ucapan itu;
# ('nama', bagian) = bagian 0..1 dari ucapan; ('nama', bagian, tambahan detik).

def edge(s, head=0, tail=0):
    """Indeks huruf di awal (head huruf pertama) dan di akhir (tail huruf terakhir) kata s,
    beserta harakatnya. Digunakan untuk mewarnai awalan dan akhiran."""
    base = [i for i, ch in enumerate(s) if not ('\u064b' <= ch <= '\u0652' or ch == '\u0670')]
    out = set()
    if head:
        out |= set(range(0, base[head] if head < len(base) else len(s)))
    if tail:
        out |= set(range(base[-tail], len(s)))
    return out


def when(K, at):
    if isinstance(at, (int, float)):
        return at
    if isinstance(at, str):
        return K.s(at)
    return K.at(at[0], at[1]) + (at[2] if len(at) > 2 else 0)


def _alpha(t, K, at, until, d=.3):
    a = R(t, when(K, at), d)
    if until is not None:
        a *= 1 - R(t, when(K, until), d)
    return a


def board(*elements):
    """Adegan yang terdiri atas unsur-unsur di bawah ini."""
    def draw(c, t, K):
        for e in elements:
            e(c, t, K)
    return draw


def A(s, y, at=0, sz=150, gold=(), until=None, x=W / 2, limit=960, col=NAVY, words=(), head=0, tail=0):
    """Kalimat Arab. gold: nomor kata yang penandanya emas. words: nomor kata yang seluruhnya emas.
    head, tail: jumlah huruf awal dan akhir yang emas (untuk satu kata)."""
    def e(c, t, K):
        a = _alpha(t, K, at, until)
        if a <= 0:
            return
        sets = set().union(*[sign_of(s, n) for n in gold]) if gold else set()
        sets |= edge(s, head, tail)
        ar(c, s, y, sz, a, x=x, limit=limit,
           ink=lambda w, cl: (GOLD if cl in sets or w in words else col, a))
    return e


def L(s, y, at=0, sz=64, col=NAVY, until=None, x=W / 2, f=BD, limit=960):
    """Teks Latin tebal."""
    return lambda c, t, K: latin(c, s, y, sz, _alpha(t, K, at, until), col, f, x=x, limit=limit)


def N(s, y, at=0, sz=42, col=MUTED, until=None, x=W / 2):
    """Catatan miring."""
    return lambda c, t, K: note(c, s, y, _alpha(t, K, at, until), sz, col, x=x)


def Row(i, word, label, at=0, lit=None, until=None, y=720, pitch=165, sign=True, move=None, head=0, tail=0):
    """Baris kata: kata Arab di kanan, keterangan di kiri.

    lit: waktu keterangan berubah menjadi emas. move: (waktu, jumlah baris) untuk bergeser.
    sign: True = penanda kata pertama emas; angka = penanda kata nomor itu; False = tanpa emas.
    """
    def e(c, t, K):
        a = _alpha(t, K, at, until)
        if a <= 0:
            return
        g = R(t, when(K, lit), .3) if lit is not None else 0
        dy = pitch * move[1] * R(t, when(K, move[0]), .7) if move else 0
        plain = sign is False or head or tail
        ink = None if plain else signs(word, {0 if sign is True else sign: 1}, a)
        if head or tail:
            part = edge(word, head, tail)
            ink = lambda w, cl: (GOLD if cl in part else NAVY, a)  # noqa: E731
        word_rows(c, [(word, ink, label, mix(NAVY, GOLD, g), a, dy)], y + i * pitch, pitch)
    return e


def Chg(y, old, new, label, at=0, then=None, until=None, sign=True):
    """Perubahan satu kata: bentuk lama di kanan, panah, bentuk baru di kiri."""
    def e(c, t, K):
        a = _alpha(t, K, at, until)
        if a <= 0:
            return
        b = a * R(t, when(K, then if then is not None else at) + (.4 if then is None else 0), .4)
        panel(c, 90, y, 900, 230, a, NAVY, .06)
        fade = a * lerp(1, .45, b)
        ar(c, old, y + 135, 110, fade, x=780, limit=300, ink=signs(old, {0: 1}, fade) if sign else None)
        arrow(c, W / 2, y + 100, b, 90, left=True)
        ar(c, new, y + 135, 110, b, x=300, limit=300, ink=signs(new, {0: 1}, b) if sign else None)
        latin(c, label, y + 205, 38, a, MUTED, IT, limit=840)
    return e


def Box(y, h, title, sub=None, at=0, until=None, solid=False, arab=None, lit=None):
    """Kartu berisi judul, keterangan, dan (bila ada) tulisan Arab di sisi kanan.

    lit: (mulai, selesai) kartu menjadi navy penuh selama rentang itu.
    """
    def e(c, t, K):
        a = _alpha(t, K, at, until)
        if a <= 0:
            return
        on = 1 if solid else 0
        if lit:
            on = R(t, when(K, lit[0]), .3) * (1 - R(t, when(K, lit[1]), .3))
        panel(c, 90, y, 900, h, a, NAVY, lerp(.06, 1, on))
        cx = 140 if arab else W / 2
        an = 0 if arab else .5
        lim = 520 if arab else 820
        ty = y + h / 2 + (0 if sub else 22)
        latin(c, title, ty, min(84, h * .3), a, mix(NAVY, BG, on), BD, x=cx, limit=lim, an=an)
        if sub:
            latin(c, sub, ty + min(60, h * .22), min(46, h * .17), a, mix(MUTED, mix(BG, GOLD, .8), on), IT,
                  x=cx, limit=lim, an=an)
        if arab:
            ar(c, arab, y + h / 2 + h * .14, min(120, h * .42), a, x=800, limit=320, col=mix(GOLD, GOLD, on))
    return e


def Q(options, correct, ask, reveal, y=760, out=None, arabic=False):
    """Tebak dulu, lalu dibuka."""
    return lambda c, t, K: quiz(c, t, when(K, ask), when(K, reveal), options, correct, y,
                                when(K, out) if out is not None else None, arabic)


def Big(s, y, at=0, sz=560, col=GOLD, until=None):
    """Angka atau kata sangat besar."""
    return lambda c, t, K: text(c, s, W / 2, y, sz, col, _alpha(t, K, at, until), BD)


def End(next_title):
    """Adegan penutup; memerlukan ucapan bernama 'next'."""
    return lambda c, t, K: closing(c, t, 0, K.s('next'), next_title)
