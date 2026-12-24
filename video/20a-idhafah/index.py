"""Video 20a --- Idhafah. Tegak, mengalir mengikuti suara.

Sumber isi: textbook/pelajaran-20.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, lerp, mix, text
from tegak import SIZE, W, ar, closing, frame_box, latin, note, panel, quiz, signs  # noqa: F401

ALONE = ['كِتَابٌ', 'الطَّالِبُ']
JOINED = 'كِتَابُ الطَّالِبِ'
LAYERED = 'كِتَابُ ابْنِ الْمُسْلِمِ'
BISMILLAH = 'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ'


def s_pembuka(c, t, K):
    rows = [("Indonesia", "kitab murid", None, 0),
            ("Inggris", "the student\u2019s book", "\u2019s", K.at('hook', .25)),
            ("Arab", None, None, K.at('hook', .6))]
    for i, (lang, phrase, extra, at) in enumerate(rows):
        a = R(t, at, .3)
        y = 340 + i * 300
        panel(c, 90, y, 900, 250, a, NAVY, 1 if i == 2 else .06)
        latin(c, lang, y + 70, 42, a, mix(BG, GOLD, .8) if i == 2 else MUTED, IT, x=140, an=0)
        if phrase:
            latin(c, phrase, y + 175, 84, a, f=BD)
        else:
            ar(c, JOINED, y + 185, 120, a, ink=signs(JOINED, {0: 1, 1: 1}, a, BG))


def s_gabung(c, t, K):
    a = R(t, 0, .3)
    j = R(t, K.s('tanwin'), .5)
    for i, word in enumerate(ALONE):
        ar(c, word, 500, 150, a * (1 - j), x=770 - i * 460, limit=420, ink=signs(word, {0: 1}, a * (1 - j)))
    latin(c, "kitab", 600, 48, a * (1 - j), MUTED, IT, x=770)
    latin(c, "murid", 600, 48, a * (1 - j), MUTED, IT, x=310)
    ar(c, JOINED, 500, 170, j, ink=signs(JOINED, {0: 1, 1: 1}, j))
    steps = [('tanwin', "kata pertama: tanpa tanwin, tanpa alif-lam"), ('kasrah', "kata kedua: berakhir kasrah")]
    for i, (cue, label) in enumerate(steps):
        s = R(t, K.s(cue) + .3, .3)
        panel(c, 120, 700 + i * 170, 840, 135, s, NAVY, .06)
        latin(c, label, 785 + i * 170, 50, s, f=BD, limit=760)
    m = R(t, K.s('arti'), .3)
    latin(c, "kitab si murid", 1130, 84, m, GOLD, BD)
    i = R(t, K.at('arti', .5), .3)
    ar(c, 'إِضَافَةٌ', 1290, 90, i, x=720, limit=280)
    latin(c, "idhafah", 1275, 72, i, f=BD, x=400)


def s_lapis(c, t, K):
    a = R(t, 0, .3)
    words = LAYERED.split(' ')
    g = R(t, K.s('semua'), .3)
    ar(c, LAYERED, 500, 150, a, ink=signs(LAYERED, {0: 0, 1: g, 2: g}, a))
    latin(c, "kitab anak si Muslim", 645, 60, R(t, K.at('tiga', .5), .3), f=BD)
    for i, (word, label) in enumerate(zip(words, ["kitab", "anak", "si Muslim"])):
        s = R(t, K.s('tiga') + i * .45, .3)
        y = 740 + i * 165
        panel(c, 140 + i * 40, y, 800 - i * 40, 137, s, NAVY, .06)
        ar(c, word, y + 95, 92, s, x=760, limit=320, ink=signs(word, {0: g if i else 0}, s))
        latin(c, label, y + 86, 54, s, f=BD, x=200 + i * 40, an=0)
    note(c, "sesudah kata pertama: semua berakhir kasrah", 1290, g, col=GOLD)


def s_tebak(c, t, K):
    latin(c, "Pena Zaid", 420, 100, R(t, K.at('soal', .3), .3), f=BD)
    out = K.s('ajak')
    quiz(c, t, K.at('soal', .5), K.s('jawab'), ['قَلَمُ زَيْدٍ', 'قَلَمٌ زَيْدٌ'], 0, y=560, out=out, arabic=True)
    b = R(t, out + .2, .4)
    ar(c, BISMILLAH, 760, 120, b)
    note(c, "kata mana yang berakhir kasrah?", 900, b, 48, GOLD)


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), 'Bilangan 3 sampai 10')


SCENES = [s_pembuka, s_gabung, s_lapis, s_tebak, s_penutup]
