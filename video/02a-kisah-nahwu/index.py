"""Video 02a --- Kisah Lahirnya Ilmu Nahwu. Tegak, mengalir mengikuti suara.

Sumber isi: textbook/pelajaran-02 (Ali bin Abi Thalib dan Abu al-Aswad). Kisah
putri Abu al-Aswad adalah riwayat masyhur di luar textbook; perlu diperiksa pengajar.
"""
import math
import random

from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, lerp, mix, pill, rrect, text
from tegak import SIZE, W, ar, closing, cross, frame_box, latin, note, panel, signs, tick  # noqa: F401

ASKED = 'مَا أَجْمَلُ السَّمَاءِ'    # terucap: "apa yang paling indah di langit?"
MEANT = 'مَا أَجْمَلَ السَّمَاءَ'    # dimaksud: "alangkah indahnya langit!"
ANSWER = 'نُجُومُهَا'
KALAM = 'الكَلامُ كُلُّهُ اسْمٌ وَفِعْلٌ وَحَرْفٌ'

_rng = random.Random(7)
STARS = [(_rng.random(), _rng.random(), 3 + 7 * _rng.random() ** 2, 6.3 * _rng.random()) for _ in range(46)]


def sky(c, t, y, h, al):
    """Langit malam: panel navy dengan bintang emas yang berkelip."""
    if al <= .004:
        return
    panel(c, 90, y, 900, h, al, NAVY, 1, 36)
    for u, v, r, ph in STARS:
        glow = .55 + .45 * math.sin(t * 2.2 + ph)
        c.new_path()
        c.arc(130 + u * 820, y + 40 + v * (h - 80), r, 0, 7)
        c.set_source_rgba(*GOLD, al * glow)
        c.fill()


def s_pembuka(c, t, K):
    sky(c, t, 330, 760, R(t, 0, .6))


def s_kisah(c, t, K):
    h = lerp(760, 420, R(t, 0, .7))
    sky(c, t, lerp(330, 250, R(t, 0, .7)), h, 1)
    a = R(t, K.s('salah'), .3)
    note(c, "Putrinya berkata", 745, a)
    ar(c, ASKED, 960, 150, a, ink=signs(ASKED, {1: a, 2: a}, a))
    b = R(t, K.s('jawab'), .3)
    note(c, "Ayahnya menjawab", 1085, b)
    ar(c, ANSWER, 1240, 120, b, x=380, limit=420)
    latin(c, "bintang-bintangnya", 1225, 52, b, f=BD, x=730, limit=440)
    k = R(t, K.s('heran') + .3, .3)
    cross(c, 150, 1205, 34, k)
    note(c, "ia tidak bertanya, ia sedang kagum", 1345, R(t, K.at('heran', .5), .3), col=GOLD)


def card(c, t, y, label, sentence, meaning, a, mark, good):
    if a <= 0:
        return
    panel(c, 90, y, 900, 420, a, NAVY, .06)
    frame_box(c, 90, y, 900, 420, a * mark, GOLD if good else MUTED)
    text(c, label, 140, y + 70, 42, MUTED, a, IT, an=0)
    ar(c, sentence, y + 230, 140, a, limit=780, ink=signs(sentence, {1: 1, 2: 1}, a))
    latin(c, meaning, y + 350, 54, a, f=BD, limit=780)
    (tick if good else cross)(c, 920, y + 70, 34, a * mark)


def s_beda(c, t, K):
    mark = R(t, K.s('arti2') + .6, .3)
    card(c, t, 300, "Yang terucap", ASKED, "Apa yang paling indah di langit?", R(t, 0, .4), mark, False)
    card(c, t, 760, "Yang dimaksud", MEANT, "Alangkah indahnya langit!", R(t, K.s('benar'), .4), mark, True)
    note(c, "huruf sama, harakat akhir berbeda", 1270, R(t, K.s('sama') + .2, .4), col=GOLD)


def person(c, y, name, sub, a, solid):
    pill(c, name, W / 2, y, a, solid, 60)
    note(c, sub, y + 78, a, 38)


def link(c, y0, y1, a):
    if a <= 0:
        return
    c.set_source_rgba(*GOLD, a)
    c.set_line_width(5)
    c.move_to(W / 2, y0)
    c.line_to(W / 2, lerp(y0, y1, a))
    c.stroke()


def s_lahir(c, t, K):
    a = R(t, K.at('ali', .55), .4)
    person(c, 380, "Ali bin Abi Thalib", "radhiyallahu 'anhu  \u00b7  w. 40 H", a, True)
    b = R(t, K.s('abu'), .4)
    link(c, 500, 590, b)
    person(c, 660, "Abu al-Aswad ad-Du'ali", "w. 69 H", b, False)
    n = R(t, K.at('abu', .5), .4)
    link(c, 780, 850, n)
    ar(c, KALAM, 960, 96, n, limit=900)
    note(c, "\u201cSeluruh kalam terbagi atas tiga: isim, fi'il, dan harf.\u201d", 1060, n, 40)
    latin(c, "ilmu nahwu", 1200, 110, R(t, K.at('abu', .7), .4), GOLD, BD)
    note(c, "riwayat masyhur", 1280, n, 34)


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), "Al-Qur'an dan kaidah bahasa Arab")


SCENES = [s_pembuka, s_kisah, s_beda, s_lahir, s_penutup]
