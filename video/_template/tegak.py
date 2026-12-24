"""Tata letak video tegak (ponsel): ukuran, teks layar yang mengikuti suara, dan
bentuk-bentuk yang digunakan berulang (judul, kalimat Arab, kuis, kartu penutup).

Bagian bawah dan sisi kanan layar tertutup tombol aplikasi (Shorts, Reels,
TikTok). Isi penting diletakkan di antara SAFE_TOP dan SAFE_BOTTOM.
"""
import re

from gambar import (AR, BD, BG, GOLD, IT, MUTED, NAVY, RG, R, ar_extent, ar_paint, ar_width, lerp, logo, mix,
                    pill, rrect, sign_of, text, width)

W, H = 1080, 1920
SIZE = (W, H)
SAFE_TOP = 200
SAFE_BOTTOM = 1500
CAPTION_Y = 1455   # garis dasar teks layar
THINK = 3.0        # detik berpikir pada tebakan, sebelum jawaban dibuka; sama dengan jeda sesudah [soal]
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
    sz = fit(t, sz, limit)
    box = _box_at(c, x, y)
    if box:
        # tulisan di dalam kotak: kecilkan dan geser sampai harakatnya tidak menyentuh tepi kotak
        top, bottom = box[0] + BOX_PAD, box[1] - BOX_PAD
        up, down = ar_extent(t, sz)
        k = min(1, (bottom - top) / (up + down))
        sz, up, down = sz * k, up * k, down * k
        y = min(max(y, top + up), bottom - down)
    ar_paint(c, t, x, y, sz, ink or (lambda w, cl: (col, al)))


BOX_PAD = 8
_boxes = {'c': None, 'rects': []}   # kotak yang sudah digambar pada frame ini


def _box(c, x, y, w, h):
    if _boxes['c'] is not c:
        _boxes['c'] = c
        _boxes['rects'] = []
    _boxes['rects'].append((x, y, w, h))


def _box_at(c, x, y):
    """(atas, bawah) kotak terkecil yang memuat titik (x, y) pada frame ini, atau None."""
    if _boxes['c'] is not c:
        return None
    hit = [r for r in _boxes['rects'] if r[0] <= x <= r[0] + r[2] and r[1] <= y <= r[1] + r[3]]
    if not hit:
        return None
    r = min(hit, key=lambda r: r[3])
    return r[1], r[1] + r[3]


def ar_in(c, t, top, height, sz, al=1, x=W / 2, limit=960, ink=None, col=NAVY, pad=14):
    """Kalimat Arab di dalam kotak setinggi height mulai dari top.

    Ukuran huruf dikecilkan sampai seluruh tulisan, termasuk harakatnya, muat dengan
    jarak pad dari tepi atas dan bawah. Tulisan ditengahkan menurut tinggi tintanya.
    """
    sz = fit(t, sz, limit)
    up, down = ar_extent(t, sz)
    k = min(1, (height - 2 * pad) / (up + down))
    ar_paint(c, t, x, top + height / 2 + (up - down) * k / 2, sz * k, ink or (lambda w, cl: (col, al)))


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
    _box(c, x, y, w, h)
    rrect(c, x, y, w, h, r)
    c.set_source_rgba(*mix(BG, fill, tint), al)
    c.fill()


def frame_box(c, x, y, w, h, al, col=NAVY, lw=4, r=22, dash=False):
    if al <= .004:
        return
    _box(c, x, y, w, h)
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
    h, pitch = (190, 220) if arabic else (150, 190)
    # waktu berpikir: garis emas menyusut selama THINK detik sebelum jawaban dibuka
    left = min(1, max(0, (reveal - t) / THINK))
    if 0 < left < 1:
        by = y + (len(options) - 1) * pitch + h + 34
        c.set_source_rgba(*GOLD, gone)
        c.rectangle(W / 2 - 420 * left, by, 840 * left, 10)
        c.fill()
    for i, label in enumerate(options):
        a = R(t, ask + i * .15, .3) * gone
        if a <= 0:
            continue
        oy = y + i * pitch
        right = i == correct
        panel(c, 120, oy, 840, h, a * lerp(1, 1 if right else .45, shown), NAVY, lerp(.08, 1 if right else .08, shown))
        frame_box(c, 120, oy, 840, h, a * lerp(1, 1 if right else .35, shown))
        ink = mix(NAVY, BG, shown) if right else NAVY
        la = a * lerp(1, 1 if right else .45, shown)
        if arabic:
            ar_in(c, label, oy, h, 96, la, x=490, limit=620, col=ink)
        else:
            latin(c, label, oy + 96, 62, la, ink, BD, limit=640)
        if right:
            tick(c, 880, oy + h / 2, 38, shown * gone)
        else:
            cross(c, 880, oy + h / 2, 38, shown * gone)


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
        ar_in(c, word, ry, pitch - 28, pitch * .58, al, x=x + w - 190, limit=330, ink=ink, pad=8)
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
    _clear(elements)

    def draw(c, t, K):
        for e in elements:
            e(c, t, K)
    return draw


CLEAR = 12   # jarak minimal antara catatan dan tinta tulisan Arab di dekatnya
NUDGE = 40   # geseran terbesar yang dilakukan otomatis


def _clear(elements):
    """Geser catatan dan teks Latin (N, L) yang menyentuh tulisan Arab (A) menjauh darinya.

    Tinggi tulisan Arab dihitung dari tintanya, termasuk harakat. Teks di atas garis dasar
    tulisan Arab digeser ke atas, teks di bawahnya digeser ke bawah.
    """
    def cue(spec):
        return spec if isinstance(spec, str) else spec[0] if isinstance(spec, tuple) else None

    def apart(p, q):
        """True bila p hilang pada ucapan yang sama dengan munculnya q."""
        return cue(p[1]) is not None and cue(p[1]) == cue(q[0])

    arabs = [e for e in elements if hasattr(e, 'arab')]
    for e in elements:
        if not hasattr(e, 'text'):
            continue
        x, y, sz = e.text
        for other in arabs:
            ax, ay, half, up, down = other.arab
            if abs(x - ax) > half + 200 or apart(e.span, other.span) or apart(other.span, e.span):
                continue
            top, bottom = y - sz * .72, y + sz * .24
            if bottom <= ay - up - CLEAR or top >= ay + down + CLEAR:
                continue
            dy = ay - up - CLEAR - bottom if y < ay else ay + down + CLEAR - top
            # tumpang-tindih yang besar berarti kedua unsur tampil bergantian di tempat yang sama
            if abs(dy) <= NUDGE and abs(dy) > abs(e.shift['dy']):
                e.shift['dy'] = dy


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
    size = fit(s, sz, limit)
    e.arab = (x, y, ar_width(s, size) / 2, *ar_extent(s, size))
    e.span = (at, until)
    return e


def L(s, y, at=0, sz=64, col=NAVY, until=None, x=W / 2, f=BD, limit=960):
    """Teks Latin tebal."""
    shift = {'dy': 0}

    def e(c, t, K):
        latin(c, s, y + shift['dy'], sz, _alpha(t, K, at, until), col, f, x=x, limit=limit)
    e.text, e.shift, e.span = (x, y, sz), shift, (at, until)
    return e


def N(s, y, at=0, sz=42, col=MUTED, until=None, x=W / 2):
    """Catatan miring."""
    shift = {'dy': 0}

    def e(c, t, K):
        note(c, s, y + shift['dy'], _alpha(t, K, at, until), sz, col, x=x)
    e.text, e.shift, e.span = (x, y, sz), shift, (at, until)
    return e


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
        ar_in(c, old, y, 170, 110, fade, x=780, limit=300, ink=signs(old, {0: 1}, fade) if sign else None, pad=8)
        arrow(c, W / 2, y + 85, b, 90, left=True)
        ar_in(c, new, y, 170, 110, b, x=300, limit=300, ink=signs(new, {0: 1}, b) if sign else None, pad=8)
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
            ar_in(c, arab, y, h, min(120, h * .42), a, x=800, limit=320, col=GOLD, pad=10)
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
