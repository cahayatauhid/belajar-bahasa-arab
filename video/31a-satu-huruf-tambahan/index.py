"""Video 31a --- Satu Huruf Tambahan. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 31.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('كَتَبَ', 620, 0, 200),
        L("+ 1 huruf", 800, ('hook', .2), 84, GOLD),
    ),
    board(
        Chg(300, 'دَخَلَ', 'أَدْخَلَ', "masuk menjadi memasukkan", 'af', ('af', .5), sign=False),
        Chg(570, 'عَلِمَ', 'عَلَّمَ', "mengetahui menjadi mengajarkan", 'faa', ('faa', .5), sign=False),
        Chg(840, 'كَتَبَ', 'كَاتَبَ', "menulis menjadi saling berkirim surat", 'fa', ('fa', .5), sign=False),
    ),
    board(
        Box(300, 230, "membuat", "hamzah di depan", ('pola', .4), arab='أَفْعَلَ'),
        Box(550, 230, "menguatkan, membuat", "huruf tengah digandakan", ('pola', .6), arab='فَعَّلَ'),
        Box(800, 230, "saling", "alif sesudah huruf pertama", ('pola', .8), arab='فَاعَلَ'),
        A('مُعَلِّمٌ', 1230, 'ajak', 140, col=GOLD),
        N("dari pola yang mana?", 1335, 'ajak', 44, GOLD),
    ),
    board(End('Dua huruf tambahan')),
]
