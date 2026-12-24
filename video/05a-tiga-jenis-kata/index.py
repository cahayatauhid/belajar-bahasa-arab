"""Video 05a --- Tiga Jenis Kata. Tegak, mengalir mengikuti suara.

Sumber isi: textbook/pelajaran-05.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, lerp, mix, text
from tegak import SIZE, W, ar, closing, frame_box, latin, note, panel, per_word, quiz  # noqa: F401

KINDS = [  # nama ucapan, istilah, tulisan Arab, penjelasan, contoh
    ('isim', "Isim", 'اسْمٌ', "nama, benda, sifat", ['زَيْدٌ', 'كِتَابٌ', 'كَرِيمٌ']),
    ('fiil', "Fi'il", 'فِعْلٌ', "kata kerja, terikat waktu", ['كَتَبَ', 'يَكْتُبُ', 'اكْتُبْ']),
    ('harf', "Harf", 'حَرْفٌ', "kata penghubung", ['مِنْ', 'إِلَى', 'فِي']),
]
SENTENCE = 'ذَهَبَ زَيْدٌ إِلَى الْمَدِينَةِ'
ROLES = ["Fi'il", "Isim", "Harf", "Isim"]


def s_pembuka(c, t, K):
    text(c, "3", W / 2, 860, 620, GOLD, R(t, K.at('hook', .55), .3), BD)
    note(c, "jenis kata", 980, R(t, K.at('hook', .6), .3), 60)


def s_kelompok(c, t, K):
    for i, (cue, name, arab, desc, samples) in enumerate(KINDS):
        a = R(t, K.s(cue), .35)
        if a <= 0:
            continue
        y = 290 + i * 345
        nxt = K.s(KINDS[i + 1][0]) if i < 2 else K.dur
        now = a * (1 - R(t, nxt, .3))
        panel(c, 90, y, 900, 315, a, NAVY, lerp(.06, 1, now))
        ink = mix(NAVY, BG, now)
        latin(c, name, y + 95, 84, a, ink, BD, x=140, an=0)
        ar(c, arab, y + 125, 90, a, x=830, limit=260, col=mix(GOLD, GOLD, now))
        latin(c, desc, y + 155, 44, a, mix(MUTED, BG, now), IT, x=140, an=0)
        for j, s in enumerate(samples):
            ar(c, s, y + 265, 84, a * R(t, K.s(cue) + .5 + j * .25, .3), x=820 - j * 280, limit=250, col=ink)


def s_tebak(c, t, K):
    a = R(t, 0, .3)
    ar(c, 'كِتَابٌ', 500, 200, a, limit=700)
    note(c, "kitab, buku", 670, a, 48)
    quiz(c, t, K.at('soal', .5), K.s('jawab'), ["Isim", "Fi'il", "Harf"], 0, y=760)


def s_kalimat(c, t, K):
    a = R(t, 0, .4)
    words = SENTENCE.split(' ')
    ar(c, SENTENCE, 520, 130, a)
    latin(c, "Zaid telah pergi ke Madinah.", 640, 50, R(t, K.s('arti'), .3), MUTED, IT)
    for i, (word, role) in enumerate(zip(words, ROLES)):
        s = R(t, K.at('kalimat', .35) + i * .35, .3)
        y = 740 + i * 150
        panel(c, 140, y, 800, 124, s, NAVY, .06)
        ar(c, word, y + 86, 84, s, x=740, limit=330)
        latin(c, role, y + 80, 58, s, GOLD if role == "Isim" else NAVY, BD, x=190, an=0)


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), "Tanda pengenal isim dan fi'il")


SCENES = [s_pembuka, s_kelompok, s_tebak, s_kalimat, s_penutup]
