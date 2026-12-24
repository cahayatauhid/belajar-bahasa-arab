"""Video 12a --- Tabi': Kata yang Mengikuti. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 12 (na'at). Kalimat ketiga disusun dari kosakata pelajaran itu; perlu diperiksa pengajar.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

BISMILLAH = 'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ'

SCENES = [
    board(
        A('الرَّجُلُ الْكَرِيمُ', 760, 0, 170, gold=(0, 1)),
        N("lelaki yang mulia", 890, 0, 50),
    ),
    board(
        N("rafa': keduanya dhammah", 310, 'rafa', col=GOLD),
        A('جَاءَ الرَّجُلُ الْكَرِيمُ', 470, 'rafa', 130, gold=(1, 2)),
        L("Lelaki yang mulia itu datang.", 580, 'rafa', 46, MUTED, f=IT),
        N("nashb: keduanya fathah", 655, 'nashb', col=GOLD),
        A('رَأَيْتُ رَجُلًا كَرِيمًا', 810, 'nashb', 130, gold=(1, 2)),
        L("Saya melihat seorang lelaki yang mulia.", 920, 'nashb', 46, MUTED, f=IT),
        N("jarr: keduanya kasrah", 990, 'jarr', col=GOLD),
        A('مَرَرْتُ بِرَجُلٍ كَرِيمٍ', 1150, 'jarr', 130, gold=(1, 2)),
        L("Saya melewati seorang lelaki yang mulia.", 1265, 'jarr', 46, MUTED, f=IT),
    ),
    board(
        A('تَابِعٌ', 520, 0, 200, col=GOLD, until='ajak'),
        L("tabi'", 730, 0, 84, until='ajak'),
        N("kata yang mengikuti kata sebelumnya", 810, 0, 44, until='ajak'),
        A(BISMILLAH, 760, ('ajak', 0, .3), 120),
        N("kata mana yang mengikuti?", 900, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End('Hal: keterangan keadaan')),
]
