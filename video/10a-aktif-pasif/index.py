"""Video 10a --- Dari Aktif ke Pasif. Tegak, mengalir mengikuti suara.

Sumber isi: textbook/pelajaran-10. Ayat hanya ditampilkan, tidak dibacakan suara.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, lerp, mix, text
from tegak import SIZE, W, ar, arrow, closing, cross, frame_box, latin, note, panel, signs, word_rows  # noqa: F401

ACTIVE = 'ضَرَبَ زَيْدٌ عَمْرًا'
PASSIVE = 'ضُرِبَ عَمْرٌو'
AYAH = 'شَهْرُ رَمَضَانَ الَّذِيٓ أُنزِلَ فِيهِ الْقُرْءَانُ'   # QS Al-Baqarah: 185, ejaan textbook Pelajaran 10
PITCH = 165


def mark(word, al):
    return signs(word, {0: 1}, al)


def vowels(al):
    """ink: semua harakat berwarna emas (untuk menunjukkan perubahan harakat fi'il)."""
    return lambda w, cl: (GOLD if cl % 2 else NAVY, al)


def s_pembuka(c, t, K):
    a = R(t, 0, .4)
    panel(c, 240, 560, 600, 200, a, NAVY, .08)
    frame_box(c, 240, 560, 600, 200, a, MUTED, dash=True)
    text(c, "?", W / 2, 705, 150, GOLD, a, BD)
    note(c, "pelaku", 830, a, 48)
    latin(c, "kejadiannya tetap disebut", 1000, 60, R(t, K.at('hook', .3), .4), f=BD)


def s_aktif(c, t, K):
    a = R(t, 0, .3)
    gone = R(t, K.at('buang', .5), .5)
    ar(c, ACTIVE, 480, 150, a, ink=signs(ACTIVE, {1: 1, 2: 1}, a))
    latin(c, "Zaid memukul Amr.", 600, 54, R(t, K.s('arti'), .3), MUTED, IT)
    word_rows(c, [
        ('ضَرَبَ', None, "memukul", NAVY, a, 0),
        ('زَيْدٌ', mark('زَيْدٌ', a * (1 - .75 * gone)), "pelaku  \u00b7  un", NAVY, a * (1 - .75 * gone), 0),
        ('عَمْرًا', mark('عَمْرًا', a), "objek  \u00b7  an", NAVY, a, 0),
    ], 720, PITCH)
    cross(c, 990, 720 + PITCH + 68, 34, gone)


def change(c, y, old, new, label, a, b, ink_old, ink_new):
    panel(c, 90, y, 900, 230, a, NAVY, .06)
    ar(c, old, y + 135, 110, a * lerp(1, .45, b), x=780, limit=300, ink=ink_old)
    arrow(c, W / 2, y + 100, b, 90, left=True)
    ar(c, new, y + 135, 110, b, x=300, limit=300, ink=ink_new)
    latin(c, label, y + 205, 38, a, MUTED, IT)


def s_pasif(c, t, K):
    a = R(t, 0, .3)
    b = R(t, K.at('naik', .5), .4)
    change(c, 300, 'عَمْرًا', 'عَمْرٌو', "objek menjadi pengganti pelaku: an menjadi un", a, b,
           mark('عَمْرًا', a * lerp(1, .45, b)), mark('عَمْرٌو', b))
    f = R(t, K.s('fiil'), .3)
    g = R(t, K.at('fiil', .5), .4)
    change(c, 570, 'ضَرَبَ', 'ضُرِبَ', "harakat kata kerja berubah", f, g, vowels(f * lerp(1, .45, g)), vowels(g))
    p = R(t, K.s('p1'), .3)
    ar(c, PASSIVE, 1040, 170, p, ink=signs(PASSIVE, {1: 1}, p))
    latin(c, "Amr dipukul.", 1180, 64, R(t, K.s('arti2'), .3), f=BD)
    note(c, "pelaku tidak disebut", 1260, R(t, K.s('arti2') + .3, .3))


def s_guna(c, t, K):
    a = R(t, 0, .3)
    for i, (label, at) in enumerate([("pelaku tidak diketahui", .25), ("pelaku tidak perlu disebut", .6)]):
        s = R(t, K.at('guna', at), .3)
        panel(c, 140, 320 + i * 170, 800, 135, s, NAVY, .06)
        latin(c, label, 405 + i * 170, 56, s, f=BD, limit=720)
    q = R(t, K.s('ajak'), .4)
    n = AYAH.split(' ').index('أُنزِلَ')
    ar(c, AYAH, 900, 100, q, ink=lambda w, cl: (GOLD if w == n else NAVY, q))
    note(c, "QS Al-Baqarah: 185", 990, q, 38)
    latin(c, [("unzila", BD, GOLD), (": aktif atau pasif?", BD, NAVY)], 1150, 64, R(t, K.at('ajak', .5), .3))


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), "Idhafah: dua kata, satu makna")


SCENES = [s_pembuka, s_aktif, s_pasif, s_guna, s_penutup]
