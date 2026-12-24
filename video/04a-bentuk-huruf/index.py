"""Video 04a --- Huruf yang Berubah Bentuk. Tegak, mengalir mengikuti suara.

Sumber isi: textbook/pelajaran-04.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, lerp, mix, text
from tegak import SIZE, W, ar, closing, frame_box, latin, note, panel  # noqa: F401

T = '\u0640'  # garis penyambung (tatwil)
FORMS = [  # nama ucapan, label, bentuk huruf, contoh, arti, indeks huruf ba dalam contoh
    ('ba', "Sendiri", 'ب', None, None, None),
    ('awal', "Awal", 'ب' + T, 'بَيْتٌ', "rumah", 0),
    ('tengah', "Tengah", T + 'ب' + T, 'جَبَلٌ', "gunung", 2),
    ('akhir', "Akhir", T + 'ب', 'قَلْبٌ', "hati", 4),
]
SIX = ['ا', 'د', 'ذ', 'ر', 'ز', 'و']
BROKEN = [('دَارٌ', "rumah", {0, 2}), ('رَزَقَ', "memberi rezeki", {0, 2})]


def letter(index, al, base=NAVY):
    """ink untuk ar(): huruf pada indeks tertentu (beserta harakatnya) berwarna emas."""
    def ink(w, cl):
        return (GOLD if cl in index else base, al)
    return ink


def s_pembuka(c, t, K):
    a = R(t, 0, .3)
    text(c, "A", 400, 700, 300, al=a, f=BD)
    text(c, "a", 680, 700, 300, al=R(t, .5, .3), f=BD)
    note(c, "huruf Latin: 2 bentuk", 800, a, 44)
    b = R(t, K.at('hook', .62), .3)
    for i, (_, _, form, _, _, _) in enumerate(FORMS):
        ar(c, form, 1090, 170, R(t, K.at('hook', .62) + i * .12, .3), x=870 - i * 220, limit=200, col=GOLD)
    note(c, "huruf Arab: 4 bentuk", 1220, b, 44, GOLD)


def s_bentuk(c, t, K):
    for i, (cue, label, form, word, meaning, at) in enumerate(FORMS):
        a = R(t, K.s(cue), .3)
        if a <= 0:
            continue
        y = 300 + i * 245
        nxt = K.s(FORMS[i + 1][0]) if i < 3 else K.s('titik')
        now = a * (1 - R(t, nxt, .3))
        panel(c, 90, y, 900, 215, a, NAVY, lerp(.05, .1, now))
        frame_box(c, 90, y, 900, 215, now, GOLD)
        latin(c, label, y + 125, 56, a, f=BD, x=130, an=0)
        ar(c, form, y + 140, 150, a, x=470, limit=240, col=GOLD)
        if word:
            ar(c, word, y + 108, 90, a, x=800, limit=300, ink=letter({at}, a))
            latin(c, meaning, y + 198, 38, a, MUTED, IT, x=800)
    note(c, "satu titik di bawah, di semua bentuk", 1320, R(t, K.at('titik', .4), .3), col=GOLD)


def s_enam(c, t, K):
    for i, ch in enumerate(SIX):
        a = R(t, K.at('enam', .15) + i * .15, .3)
        ar(c, ch, 480, 150, a, x=915 - i * 150, limit=140, col=GOLD)
    note(c, "alif, dal, dzal, ra, zay, waw", 580, R(t, K.at('enam', .5), .3), 44)
    for i, (word, meaning, idx) in enumerate(BROKEN):
        a = R(t, K.s('putus') + i * .5, .4)
        y = 700 + i * 330
        panel(c, 90, y, 900, 290, a, NAVY, .06)
        ar(c, word, y + 150, 150, a, limit=600, ink=letter(idx, a))
        latin(c, meaning, y + 262, 44, a, MUTED, IT)


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), 'Kalam dan kalimah')


SCENES = [s_pembuka, s_bentuk, s_enam, s_penutup]
