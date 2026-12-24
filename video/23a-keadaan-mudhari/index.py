"""Video 23a --- Tiga Keadaan Fi'il Mudhari'. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 23. Suara tidak membacakan ayat.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

IKHLAS = 'لَمْ يَلِدْ وَلَمْ يُولَدْ'

SCENES = [
    board(
        A('يَكْتُبُ', 760, 0, 220, gold=(0,)),
        N("ia menulis", 900, 0, 50),
    ),
    board(
        N("rafa': dhammah", 310, 'rafa', col=GOLD),
        A('يَكْتُبُ', 470, 'rafa', 140, gold=(0,)),
        L("ia menulis", 570, 'rafa', 46, MUTED, f=IT),
        N("nashb: fathah", 650, 'nashb', col=GOLD),
        A('لَنْ يَكْتُبَ', 810, 'nashb', 140, gold=(1,), words=(0,)),
        L("ia tidak akan menulis", 910, 'nashb', 46, MUTED, f=IT),
        N("jazm: sukun", 990, 'jazm', col=GOLD),
        A('لَمْ يَكْتُبْ', 1150, 'jazm', 140, gold=(1,), words=(0,)),
        L("ia belum menulis", 1250, 'jazm', 46, MUTED, f=IT),
    ),
    board(
        A('لَنْ', 520, 0, 220, x=760, limit=400, col=GOLD, until='ajak'),
        A('لَمْ', 520, 0, 220, x=320, limit=400, col=GOLD, until='ajak'),
        L("tidak akan", 650, 0, 54, x=760, limit=400, until='ajak'),
        L("belum", 650, 0, 54, x=320, limit=400, until='ajak'),
        N("masa depan", 720, ('beda', .6), 44, x=760, until='ajak'),
        N("masa lalu", 720, ('beda', .8), 44, x=320, until='ajak'),
        A(IKHLAS, 760, ('ajak', 0, .3), 150, words=(0,)),
        N("QS Al-Ikhlas: 3", 880, ('ajak', 0, .3), 38),
    ),
    board(End('Dhamir yang menempel')),
]
