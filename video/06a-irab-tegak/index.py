"""Video 06a (tegak) --- I'rab: Penanda Jabatan Kata. Versi ringkas dari 06a-irab.

Sumber isi: textbook/pelajaran-06.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, lerp, mix, text
from tegak import SIZE, W, ar, closing, latin, note, signs, unequal, word_rows  # noqa: F401

V1 = 'ضَرَبَ زَيْدٌ عَمْرًا'
V2 = 'ضَرَبَ عَمْرًا زَيْدٌ'
V3 = 'ضَرَبَ زَيْدًا عَمْرٌو'
PITCH = 165


def mark(word, al):
    return signs(word, {0: 1}, al)


def sentence(c, s, a, meaning, m):
    ar(c, s, 480, 150, a, ink=signs(s, {1: 1, 2: 1}, a))
    latin(c, meaning, 600, 54, m, MUTED, IT)


def s_pembuka(c, t, K):
    a = R(t, 0, .3)
    latin(c, "Zaid memukul Amr.", 600, 84, a, f=BD)
    b = R(t, K.at('hook', .4), .3)
    unequal(c, W / 2, 715, b)
    latin(c, "Amr memukul Zaid.", 880, 84, b, f=BD)
    note(c, "bahasa Indonesia: urutan menentukan arti", 1010, b, 44)
    latin(c, "Bahasa Arab: tidak.", 1180, 76, R(t, K.s('arab'), .3), GOLD, BD)


def s_penanda(c, t, K):
    a = R(t, 0, .3)
    sentence(c, V1, a, "Zaid memukul Amr.", R(t, K.s('arti'), .3))
    u = R(t, K.at('un', .05), .3)
    n = R(t, K.at('un', .5), .3)
    word_rows(c, [
        ('ضَرَبَ', None, "memukul", NAVY, a, 0),
        ('زَيْدٌ', mark('زَيْدٌ', a), "pelaku  \u00b7  un", mix(NAVY, GOLD, u), a, 0),
        ('عَمْرًا', mark('عَمْرًا', a), "objek  \u00b7  an", mix(NAVY, GOLD, n), a, 0),
    ], 720, PITCH)


def s_tukar(c, t, K):
    sw = R(t, K.s('v2'), .7)
    ar(c, V1, 480, 150, 1 - R(t, K.s('v2'), .3), ink=signs(V1, {1: 1, 2: 1}, 1 - R(t, K.s('v2'), .3)))
    ar(c, V2, 480, 150, R(t, K.s('v2') + .2, .3), ink=signs(V2, {1: 1, 2: 1}, R(t, K.s('v2') + .2, .3)))
    latin(c, "Zaid memukul Amr.", 600, 54, 1, MUTED, IT)
    word_rows(c, [
        ('ضَرَبَ', None, "memukul", NAVY, 1, 0),
        ('زَيْدٌ', mark('زَيْدٌ', 1), "pelaku  \u00b7  un", GOLD, 1, PITCH * sw),
        ('عَمْرًا', mark('عَمْرًا', 1), "objek  \u00b7  an", GOLD, 1, -PITCH * sw),
    ], 720, PITCH)
    note(c, "urutan berubah, arti tetap", 1290, R(t, K.s('tetap'), .3), col=GOLD)


def s_penanda_tukar(c, t, K):
    a = R(t, K.s('v3'), .3)
    ar(c, V2, 480, 150, .3 * (1 - a), ink=signs(V2, {1: 1, 2: 1}, .3 * (1 - a)))
    ar(c, V3, 480, 150, a, ink=signs(V3, {1: 1, 2: 1}, a))
    j = R(t, K.s('jawab'), .3)
    latin(c, "Amr memukul Zaid.", 600, 54, j, MUTED, IT)
    word_rows(c, [
        ('ضَرَبَ', None, "memukul", NAVY, a, 0),
        ('زَيْدًا', mark('زَيْدًا', a), "objek  \u00b7  an" if j > .5 else "?", GOLD, a, 0),
        ('عَمْرٌو', mark('عَمْرٌو', a), "pelaku  \u00b7  un" if j > .5 else "?", GOLD, a, 0),
    ], 720, PITCH)
    i = R(t, K.s('irab'), .3)
    ar(c, 'إِعْرَابٌ', 1310, 100, i, x=700, limit=300, col=GOLD)
    latin(c, "i'rab", 1295, 84, i, f=BD, x=380)


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), "Dari aktif ke pasif")


SCENES = [s_pembuka, s_penanda, s_tukar, s_penanda_tukar, s_penutup]
