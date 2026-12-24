"""Video 01b --- Mengapa Belajar Bahasa Arab. Tegak, mengalir mengikuti suara.

Sumber isi: textbook/pelajaran-01. Ayat hanya ditampilkan, tidak dibacakan suara.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, ar_width, ar_words, lerp, mix, pill, rrect, text
from tegak import SIZE, W, closing  # noqa: F401  (SIZE dibaca oleh render.py)

FATIHAH = 'ٱلْحَمْدُ لِلَّهِ رَبِّ ٱلْعَٰلَمِينَ'   # QS Al-Fatihah: 2, Rasm Utsmani
YUSUF = 'إِنَّآ أَنزَلْنَٰهُ قُرْءَٰنًا عَرَبِيًّا لَّعَلَّكُمْ تَعْقِلُونَ'   # QS Yusuf: 2
GLOSS = ["segala puji", "bagi Allah", "Tuhan", "seluruh alam"]
PRAYERS = [("Subuh", 2), ("Zuhur", 4), ("Asar", 4), ("Magrib", 3), ("Isya", 4)]  # rakaat fardhu, jumlah 17
DIM = (mix(NAVY, BG, .72), 1)


def fit(t, sz, limit):
    """Ukuran huruf agar kalimat Arab t tidak lebih lebar dari limit."""
    return min(sz, sz * limit / ar_width(t, sz))


def s_pembuka(c, t, K):
    out = 1 - R(t, K.s('tanya'), .4)
    # lima shalat muncul satu per satu; hitungan naik sampai 17
    span = (K.e('hook') - .3) / 5
    count = 0
    for i, (name, n) in enumerate(PRAYERS):
        a = R(t, .1 + i * span, .25)
        count += n * a
        y = 760 + i * 120
        text(c, name, 330, y, 60, al=a * out, f=BD, an=0)
        text(c, f"{n} rakaat", 750, y, 52, MUTED, a * out, an=1)
    text(c, str(round(count)), W / 2, 560, 380, GOLD, out, BD)
    text(c, "kali sehari", W / 2, 650, 56, MUTED, R(t, .3) * out, IT)
    # ayat tampil redup: dibaca, belum dipahami
    q = R(t, K.s('tanya') + .2, .5)
    ar_words(c, FATIHAH, W / 2, 820, fit(FATIHAH, 150, 940), [(DIM[0], q)] * 4)


def s_kata(c, t, K):
    sz = fit(FATIHAH, 150, 940)
    names = ['k1', 'k2', 'k3', 'k4']
    y = lerp(820, 520, R(t, 0, .6))
    inks = []
    for i, name in enumerate(names):
        end = K.s(names[i + 1]) if i < 3 else K.s('susun')
        lit = R(t, K.s(name), .25)
        now = lit * (1 - R(t, end, .3))
        inks.append((mix(mix(DIM[0], NAVY, lit), GOLD, now), 1))
    ar_words(c, FATIHAH, W / 2, y, sz, inks)
    text(c, "QS Al-Fatihah: 2", W / 2, 610, 38, MUTED, R(t, .5), IT)
    words = FATIHAH.split(' ')
    for i, name in enumerate(names):
        a = R(t, K.s(name) + .1, .3)
        if a <= 0:
            continue
        ry = 760 + i * 150 + 20 * (1 - a)
        rrect(c, 90, ry - 78, 900, 124, 22)
        c.set_source_rgba(*NAVY, .06 * a)
        c.fill()
        ar_words(c, words[i], 800, ry, 96, [(NAVY, a)])
        text(c, GLOSS[i], 140, ry - 4, 60, al=a, f=BD, an=0)


def s_terjemah(c, t, K):
    a = R(t, .1, .5)
    ar_words(c, YUSUF, W / 2, 480, fit(YUSUF, 110, 960), [(NAVY, a)] * len(YUSUF.split(' ')))
    lines = ["\u201cSesungguhnya Kami menurunkannya",
             "berupa Al-Qur'an dengan berbahasa Arab,",
             "agar kamu memahaminya.\u201d"]
    for i, line in enumerate(lines):
        text(c, line, W / 2, 640 + i * 62, 46, al=R(t, .4 + i * .15, .5), f=IT)
    text(c, "QS Yusuf: 2", W / 2, 850, 38, MUTED, R(t, .9, .5))
    # yang hanya terlihat dalam bahasa aslinya
    pill(c, "susunan kalimat", W / 2, 1040, R(t, K.at('hilang', .38), .3), True, 60)
    pill(c, "pilihan kata", W / 2, 1160, R(t, K.at('hilang', .55), .3), True, 60)
    text(c, "hanya terlihat dalam bahasa aslinya", W / 2, 1270, 42, MUTED, R(t, K.at('hilang', .7), .4), IT)


SHELVES = [("Tafsir", [7, 4, 9, 5, 8, 3, 6, 9, 5]), ("Hadits", [5, 8, 4, 9, 6, 7, 3, 8, 6]), ("Fiqh", [8, 5, 6, 3, 9, 4, 7, 5, 8])]
TRANSLATED = {(0, 1), (0, 6), (1, 2), (1, 7), (2, 4)}  # kitab yang digambarkan sudah diterjemahkan


def s_khazanah(c, t, K):
    dim = R(t, K.at('kitab', .62), .5)          # sebagian besar belum diterjemahkan
    opened = R(t, K.s('akses') + .3, 1.2)        # semuanya terbaca
    for r, (label, heights) in enumerate(SHELVES):
        base = 620 + r * 290
        la = R(t, K.at('kitab', .25 + r * .1), .3)
        text(c, label, 110, base - 200, 48, al=la, f=BD, an=0)
        c.set_source_rgba(*NAVY, la)
        c.set_line_width(5)
        c.move_to(100, base + 4)
        c.line_to(980, base + 4)
        c.stroke()
        for b, h in enumerate(heights):
            x = 120 + b * 94
            height = 80 + h * 10
            reach = R(t, K.s('akses') + .3 + b * .1, .4) if opened > 0 else 0
            closed = 0 if (r, b) in TRANSLATED else dim * (1 - reach)
            rrect(c, x, base - height, 78, height, 8)
            c.set_source_rgba(*mix(NAVY, BG, .8 * closed), la)
            c.fill_preserve()
            c.set_source_rgba(*NAVY, la * lerp(1, .35, closed))
            c.set_line_width(3)
            c.stroke()
            rrect(c, x + 14, base - height + 18, 50, 10, 5)
            c.set_source_rgba(*GOLD, la * (1 - closed))
            c.fill()
    note = dim * (1 - R(t, K.s('akses'), .3))
    text(c, "pudar: belum diterjemahkan", W / 2, 1290, 40, MUTED, note, IT)
    text(c, "langsung dari sumbernya", W / 2, 1290, 44, GOLD, R(t, K.at('akses', .5), .4), BD)


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), "Kisah lahirnya ilmu nahwu")


SCENES = [s_pembuka, s_kata, s_terjemah, s_khazanah, s_penutup]
