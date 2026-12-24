"""Video 30a --- Akar Tiga Huruf dan Wazan. Tegak, mengalir mengikuti suara.

Sumber isi: textbook/pelajaran-30 (turunan dari kataba; akar 'ain-lam-mim dari latihan).
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, lerp, mix, text
from tegak import SIZE, W, ar, arrow, closing, frame_box, latin, note, panel  # noqa: F401

FAMILY = [('كِتَابٌ', {0, 2, 5}, "kitab"), ('كَاتِبٌ', {0, 3, 5}, "katib"), ('مَكْتُوبٌ', {2, 4, 7}, "maktub")]
PATTERNS = [  # nama ucapan, pola, kata dari akar k-t-b, indeks akar, arti
    ('p1', 'فَعَلَ', 'كَتَبَ', {0, 2, 4}, "ia telah menulis"),
    ('p2', 'فَاعِلٌ', 'كَاتِبٌ', {0, 3, 5}, "penulis"),
    ('p3', 'مَفْعُولٌ', 'مَكْتُوبٌ', {2, 4, 7}, "yang ditulis"),
]
OTHER = [('عَلِمَ', {0, 2, 4}, "mengetahui"), ('عَالِمٌ', {0, 3, 5}, "alim: orang yang tahu"),
         ('مَعْلُومٌ', {2, 4, 7}, "maklum: yang diketahui")]


def root(idx, al, base=NAVY):
    """ink: huruf akar berwarna emas."""
    return lambda w, cl: (GOLD if cl in idx else base, al)


def letters(c, chars, y, al, t=None, start=0):
    for i, ch in enumerate(chars):
        a = al if t is None else al * R(t, start + i * .25, .3)
        panel(c, 700 - i * 230, y, 190, 190, a, NAVY, 1)
        ar(c, ch, y + 130, 120, a, x=795 - i * 230, limit=150, col=GOLD)


def s_pembuka(c, t, K):
    for i, (word, idx, name) in enumerate(FAMILY):
        a = R(t, K.at('hook', i * .2), .3)
        y = 340 + i * 280
        fam = R(t, K.at('hook', .65), .4)
        ar(c, word, y + 140, 150, a, x=720, limit=440, ink=root(idx if fam > .5 else set(), a))
        latin(c, name, y + 130, 72, a, f=BD, x=280)


def s_akar(c, t, K):
    letters(c, ['ك', 'ت', 'ب'], 420, 1, t, K.at('akar', .55))
    note(c, "kaf  \u00b7  ta  \u00b7  ba", 690, R(t, K.at('akar', .6), .3), 52)
    m = R(t, K.s('makna'), .3)
    latin(c, "makna dasar: menulis", 900, 72, m, f=BD)
    note(c, "akar tiga huruf", 990, m, 46, GOLD)


def table(c, t, K, rows, starts, top):
    for i, (pattern, word, idx, meaning) in enumerate(rows):
        a = R(t, starts[i], .3)
        y = top + i * 280
        panel(c, 90, y, 900, 250, a, NAVY, .06)
        if pattern:
            ar(c, pattern, y + 120, 96, a, x=280, limit=300, col=MUTED)
            arrow(c, W / 2, y + 90, a, 80)
            ar(c, word, y + 125, 120, a, x=790, limit=330, ink=root(idx, a))
        else:
            ar(c, word, y + 125, 120, a, limit=500, ink=root(idx, a))
        latin(c, meaning, y + 215, 46, a, MUTED, IT)


def s_pola(c, t, K):
    note(c, "pola", 280, R(t, 0, .3), 44, x=280)
    note(c, "akar kaf-ta-ba", 280, R(t, 0, .3), 44, GOLD, x=790)
    table(c, t, K, [(p, w, i, m) for _, p, w, i, m in PATTERNS], [K.s(cue) for cue, *_ in PATTERNS], 320)


def s_ganti(c, t, K):
    letters(c, ['ع', 'ل', 'م'], 280, R(t, 0, .3))
    starts = [K.at('ganti', .5), K.at('alim', .3), K.at('alim', .65)]
    rows = [(p, w, i, m) for (_, p, *_), (w, i, m) in zip(PATTERNS, OTHER)]
    for i, (pattern, word, idx, meaning) in enumerate(rows):
        a = R(t, starts[i], .3)
        y = 520 + i * 250
        panel(c, 90, y, 900, 222, a, NAVY, .06)
        ar(c, pattern, y + 110, 84, a, x=280, limit=300, col=MUTED)
        arrow(c, W / 2, y + 82, a, 80)
        ar(c, word, y + 115, 104, a, x=790, limit=330, ink=root(idx, a))
        latin(c, meaning, y + 192, 42, a, MUTED, IT)


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), "Lanjutkan di buku Level 1")


SCENES = [s_pembuka, s_akar, s_pola, s_ganti, s_penutup]
