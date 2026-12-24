"""Video 01a --- Peta Level 1. Pembuka seri; tegak, mengalir mengikuti suara.

Tiap fungsi menggambar satu adegan pada detik t. K memberi tahu kapan sebuah
ucapan di narasi.md mulai (K.s), selesai (K.e), dan berapa lama adegannya (K.dur).
"""
import math

from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, RG, ar_line, lerp, mix, ring, rrect, text
from tegak import SIZE, W, closing  # noqa: F401  (SIZE dibaca oleh render.py)

# Tujuh blok Level 1: (judul, nama blok di silabus, pelajaran)
BLOCKS = [
    ("Pengantar", "Mengapa, tulisan, jenis kata, i'rab", "1\u20137"),
    ("Pokok kalimat", "Marfu'at", "8\u201312"),
    ("Objek dan keterangan", "Manshubat", "13\u201318"),
    ("Kata depan dan kepemilikan", "Majrurat", "19\u201322"),
    ("Kata kerja dan perubahannya", "Majzumat", "23\u201325"),
    ("Kata ganti", "Dhamir", "26\u201328"),
    ("Pembentukan kata", "Shorf", "29\u201334"),
]
ROW_X, ROW_W, ROW_H = 80, 920, 118
ROW_TOP, ROW_PITCH = 370, 138

# Kata-kata dari contoh di textbook: (kata, x, y, ukuran)
WORDS = [
    ('زَيْدٌ', 250, 330, 120), ('قَائِمٌ', 760, 400, 110), ('ضَرَبَ', 520, 560, 150),
    ('عَمْرًا', 220, 720, 110), ('كِتَابُ', 820, 690, 120), ('الْبَيْتِ', 540, 860, 110),
    ('يَكْتُبُ', 260, 1010, 130), ('لَمْ', 800, 960, 100), ('مِنَ', 560, 1110, 100),
    ('رَجُلٌ', 830, 1190, 110), ('جَاءَ', 230, 1230, 110), ('قَامَ', 540, 300, 90),
    ('الْكَرِيمُ', 520, 1300, 100), ('الرَّجُلُ', 300, 520, 90),
]


def row_y(i):
    return ROW_TOP + i * ROW_PITCH


def row(c, i, al, active, done):
    """Satu baris peta. active: sedang dibicarakan (0..1). done: sudah dibicarakan (0..1)."""
    if al <= .004:
        return
    title, sub, lessons = BLOCKS[i]
    x, y = ROW_X, row_y(i)
    grow = 14 * active
    rrect(c, x - grow, y - grow / 4, ROW_W + 2 * grow, ROW_H + grow / 2, 22)
    c.set_source_rgba(*mix(BG, NAVY, active), al)
    c.fill_preserve()
    c.set_source_rgba(*NAVY, al * lerp(.3, 1, max(active, done)))
    c.set_line_width(3)
    c.stroke()
    ink = mix(NAVY, BG, active)
    seen = max(active, done)
    # nomor blok
    c.new_path()
    c.arc(x + 66, y + ROW_H / 2, 34, 0, 7)
    c.set_source_rgba(*mix(MUTED, GOLD, seen), al * lerp(.5, 1, seen))
    c.fill()
    text(c, str(i + 1), x + 66, y + ROW_H / 2 + 15, 46, BG, al, BD)
    ta = al * lerp(.0, 1, seen)
    text(c, title, x + 124, y + 54, 50, ink, ta, BD, an=0)
    text(c, sub, x + 124, y + 96, 34, mix(MUTED, BG, active), ta, IT, an=0)
    text(c, lessons, x + ROW_W - 34, y + 72, 40, mix(MUTED, BG, active), ta, RG, an=1)


def header(c, al):
    text(c, "Level 1", W / 2, 250, 110, al=al, f=BD)
    text(c, "34 pelajaran  \u00b7  7 blok", W / 2, 320, 44, MUTED, al)


def s_pembuka(c, t, K):
    gather = R(t, K.s('peta') + .2, 1.0)  # kata-kata berkumpul menjadi peta
    for i, (w, x, y, sz) in enumerate(WORDS):
        al = R(t, .05 + i * .07, .4) * (1 - gather) * .75
        dx = math.sin(t * .9 + i) * 14
        dy = math.cos(t * .7 + i * 2) * 10
        X = lerp(x + dx, ROW_X + 66, gather)
        Y = lerp(y + dy, row_y(i % 7) + ROW_H / 2 + 20, gather)
        ar_line(c, w, X, Y, lerp(sz, 40, gather), al)
    for i in range(7):
        row(c, i, R(t, K.s('peta') + .5 + i * .06, .5), 0, 0)
    header(c, R(t, K.e('peta') - .5, .4))


def s_peta(c, t, K):
    header(c, 1)
    names = ['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7']
    for i, name in enumerate(names):
        end = K.s(names[i + 1]) if i < 6 else K.dur + 9
        active = R(t, K.s(name), .25) * (1 - R(t, end, .25))
        done = R(t, end, .25)
        row(c, i, 1, active, done)


def s_hasil(c, t, K):
    # peta mengecil ke atas
    shrink = R(t, 0, .6)
    header(c, 1 - shrink)
    for i in range(7):
        y = lerp(row_y(i), 250 + i * 22, shrink)
        h = lerp(ROW_H, 12, shrink)
        x = lerp(ROW_X, 340, shrink)
        w = lerp(ROW_W, 400, shrink)
        fade = 1 - R(t, K.s('tanya'), .4)
        rrect(c, x, y, w, h, min(22, h / 2))
        c.set_source_rgba(*mix(BG, NAVY, shrink), fade)
        c.fill_preserve()
        c.set_source_rgba(*NAVY, fade)
        c.set_line_width(3)
        c.stroke()
    out = 1 - R(t, K.s('canda'), .4)
    # garis dari peta ke tiga tujuan
    grow = R(t, K.at('hasil', .25), .8)
    if grow > 0 and out > 0:
        c.set_source_rgba(*GOLD, out)
        c.set_line_width(6)
        c.move_to(W / 2, 430)
        c.line_to(W / 2, 430 + 110 * grow)
        c.stroke()
    for i, (name, part) in enumerate((("Al-Qur'an", .55), ("Hadits", .72), ("Kitab pemula", .86))):
        a = R(t, K.at('hasil', part), .35) * out
        if a <= 0:
            continue
        y = 570 + i * 170 + 24 * (1 - R(t, K.at('hasil', part), .35))
        rrect(c, 190, y, 700, 130, 22)
        c.set_source_rgba(*NAVY, a)
        c.fill()
        rrect(c, 190, y, 18, 130, 9)
        c.set_source_rgba(*GOLD, a)
        c.fill()
        text(c, name, W / 2, y + 86, 64, BG, a, BD)
    # satu pelajaran setiap pekan: tujuh hari, satu terisi
    wk = R(t, K.s('canda') + .3, .4) * (1 - R(t, K.s('tanya'), .4))
    if wk > 0:
        text(c, "Satu pekan", W / 2, 640, 50, MUTED, wk, IT)
        for d in range(7):
            cx = 180 + d * 120
            c.new_path()
            c.arc(cx, 780, 42, 0, 7)
            fill = R(t, K.at('canda', .6), .3) if d == 3 else 0
            c.set_source_rgba(*mix(BG, GOLD, fill), wk)
            c.fill_preserve()
            c.set_source_rgba(*mix(NAVY, GOLD, fill), wk * lerp(.45, 1, fill))
            c.set_line_width(4)
            c.stroke()
        text(c, "1 pelajaran", W / 2, 960, 96, al=wk * R(t, K.at('canda', .6), .3), f=BD)
    # tanda tanya
    q = R(t, K.s('tanya') + .2, .4)
    if q > 0:
        text(c, "?", W / 2, 900, 560, GOLD, q, BD)
        ring(c, W / 2, 740, t, K.s('tanya') + .3)


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), 'Mengapa belajar bahasa Arab')


SCENES = [s_pembuka, s_peta, s_hasil, s_penutup]
