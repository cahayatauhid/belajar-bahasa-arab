"""Video 29a --- Fi'il Madhi: Akhiran Menurut Pelaku. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 29 (tabel tashrif madhi kataba).
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('كَتَبَ', 700, 0, 220),
        L("siapa pelakunya?", 900, ('hook', .1), 64, GOLD),
    ),
    board(
        Row(0, 'كَتَبَ', "ia menulis", 'dia', y=330, pitch=180, sign=False),
        Row(1, 'كَتَبْتُ', "saya menulis", 'saya', y=330, pitch=180, tail=1),
        Row(2, 'كَتَبْتَ', "engkau menulis", 'engkau', y=330, pitch=180, tail=1),
        Row(3, 'كَتَبْنَا', "kami menulis", 'kami', y=330, pitch=180, tail=2),
        Row(4, 'كَتَبُوا', "mereka menulis", 'mereka', y=330, pitch=180, tail=2),
        N("inti tetap, akhiran berganti", 1290, 'inti', col=GOLD),
    ),
    board(
        A('كَتَبْتُ', 480, 0, 200, tail=1, until='ajak'),
        Q(["dia", "saya", "engkau"], 1, ('soal', .5), 'jawab', y=640, out='ajak'),
        L("kami menulis", 700, ('ajak', 0, .3), 84),
        L("?", 900, ('ajak', 0, .3), 200, GOLD),
    ),
    board(End("Fi'il mudhari': awalan pelaku")),
]
