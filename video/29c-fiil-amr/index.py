"""Video 29c --- Fi'il Amr dari Mudhari'. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 29.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('تَكْتُبُ', 620, 0, 180, x=760, limit=420),
        A('اكْتُبْ', 620, ('hook', .5), 180, x=320, limit=420, col=GOLD),
        N("engkau menulis", 740, 0, 46, x=760),
        N("tulislah!", 740, ('hook', .5), 46, GOLD, x=320),
    ),
    board(
        N("mulai: engkau menulis", 300, 'asal', col=GOLD),
        A('تَكْتُبُ', 470, 'asal', 150, head=1),
        N("langkah 1: awalan ta dibuang", 650, 'buang', col=GOLD),
        A('كْتُبُ', 820, 'buang', 150),
        N("langkah 2: alif di depan, sukun di akhir", 1000, 'tambah', col=GOLD),
        A('اكْتُبْ', 1170, 'tambah', 150, head=1, tail=1),
        L("Tulislah!", 1290, 'hasil', 60, GOLD),
    ),
    board(
        L("Bacalah!", 420, 0, 84, until='ajak'),
        Q(['يَقْرَأُ', 'اقْرَأْ'], 1, ('soal', .5), 'jawab', y=540, arabic=True, out='ajak'),
        L("?", 900, ('ajak', 0, .3), 260, GOLD),
    ),
    board(End('Satu huruf tambahan')),
]
