"""Video 16a --- Tamyiz. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 16. Suara tidak membacakan ayat.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        Big("20", 860, 0, 460),
        L("... apa?", 1000, ('hook', .5), 84),
    ),
    board(
        Row(0, 'عِشْرِينَ كِتَابًا', "dua puluh kitab", 'kitab', lit='nashb', y=400, pitch=200, sign=1),
        Row(1, 'كِيلُو لَحْمًا', "sekilo daging", 'daging', lit='nashb', y=400, pitch=200, sign=1),
        Row(2, 'كَأْسًا مَاءً', "segelas air", 'air', lit='nashb', y=400, pitch=200, sign=1),
        L("tamyiz: selalu nashb", 1130, 'nashb', 60, GOLD),
    ),
    board(
        Box(300, 250, "Hal", "bagaimana? dalam keadaan apa?", 0, arab='رَاكِبًا'),
        Box(580, 250, "Tamyiz", "apa? dari jenis apa?", ('beda', .5), arab='كِتَابًا'),
        A('إِنِّي رَأَيْتُ أَحَدَ عَشَرَ كَوْكَبًا', 1090, 'ajak', 120),
        N("QS Yusuf: 4", 1190, 'ajak', 38),
        N("mana tamyiznya?", 1270, 'ajak', 48, GOLD),
    ),
    board(End('Harf jarr: kata depan')),
]
