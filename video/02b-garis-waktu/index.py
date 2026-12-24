"""Video 02b --- Dari Abu al-Aswad sampai Ibn Malik. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 2.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        Big("700", 860, ('hook', .3), 420),
        N("tahun", 980, ('hook', .35), 64),
    ),
    board(
        Box(290, 300, "Abad ke-1 H", "Ali bin Abi Thalib radhiyallahu 'anhu  \u00b7  Abu al-Aswad", 'awal', lit=('awal', 'kedua')),
        Box(610, 300, "Abad ke-2 H", "Khalil bin Ahmad  \u00b7  Sibawaih", 'kedua', lit=('kedua', 'ketujuh')),
        Box(930, 300, "Abad ke-7 dan ke-8 H", "Az-Zinjani  \u00b7  Ibn Malik  \u00b7  Ibn Ajurrum  \u00b7  Ibn Hisyam", 'ketujuh', lit=('ketujuh', ('ketujuh', 1, 5))),
    ),
    board(
        Box(320, 300, "Al-Jurumiyyah", "nahwu  \u00b7  Ibn Ajurrum, w. 723 H", ('matan', .4), solid=True),
        Box(660, 300, "Tashrif al-'Izzi", "shorf  \u00b7  Az-Zinjani, w. 655 H", ('matan', .7), solid=True),
        N("dua matan pegangan Level 1", 1060, ('matan', .7), 46, GOLD),
    ),
    board(End("Al-Qur'an dan kaidah bahasa Arab")),
]
