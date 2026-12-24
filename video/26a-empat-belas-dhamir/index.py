"""Video 26a --- Empat Belas Dhamir. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 26. Suara tidak membacakan ayat.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        L("dia", 560, 0, 110),
        L("mereka", 760, ('hook', .2), 110),
        A('هُوَ  هِيَ  هُمَا  هُمْ  هُنَّ', 1040, ('hook', .6), 120, col=GOLD),
    ),
    board(
        N("satu", 400, 0, 42, x=820),
        N("dua", 400, 0, 42, x=540),
        N("banyak", 400, 0, 42, x=260),
        A('أَنَا', 540, ('saya', 0.2), 96, x=820, limit=250),
        A('نَحْنُ', 540, ('saya', 0.3), 96, x=400, limit=250),
        A('أَنْتَ', 700, ('engkau', 0.4), 96, x=820, limit=250),
        A('أَنْتُمَا', 700, ('engkau', 0.5), 96, x=540, limit=250),
        A('أَنْتُمْ', 700, ('engkau', 0.6), 96, x=260, limit=250),
        A('أَنْتِ', 860, ('engkau', 0.2), 96, x=820, limit=250),
        A('أَنْتُمَا', 860, ('engkau', 0.3), 96, x=540, limit=250),
        A('أَنْتُنَّ', 860, ('engkau', 0.4), 96, x=260, limit=250),
        A('هُوَ', 1020, ('dia', 0.5), 96, x=820, limit=250),
        A('هُمَا', 1020, ('dia', 0.6), 96, x=540, limit=250),
        A('هُمْ', 1020, ('dia', 0.2), 96, x=260, limit=250),
        A('هِيَ', 1180, ('dia', 0.3), 96, x=820, limit=250),
        A('هُمَا', 1180, ('dia', 0.4), 96, x=540, limit=250),
        A('هُنَّ', 1180, ('dia', 0.5), 96, x=260, limit=250),
        N("siapa  \u00b7  berapa  \u00b7  laki-laki atau perempuan", 1310, 'tiga', 42, GOLD),
    ),
    board(
        Big("14", 760, 0, 420, until='ajak'),
        N("kata ganti, dalam 12 bentuk", 890, 0, 52, until='ajak'),
        A('قُلْ هُوَ اللَّهُ أَحَدٌ', 760, ('ajak', 0, .3), 150),
        N("QS Al-Ikhlas: 1", 870, ('ajak', 0, .3), 38),
        N("mana kata gantinya?", 960, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End('Dhamir yang tersembunyi')),
]
