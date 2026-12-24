"""Video 28a --- Dhamir yang Tersembunyi. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 28.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('قَامَ', 700, 0, 260),
        L("ia berdiri", 880, 0, 56, MUTED, f=IT),
    ),
    board(
        N("pelaku tersembunyi", 300, 'sembunyi', col=GOLD),
        A('قَامَ', 470, 0, 150, x=700, limit=400),
        A('هُوَ', 470, ('sembunyi', .5), 150, x=330, limit=300, col=GOLD),
        L("ia berdiri", 590, 0, 48, MUTED, f=IT),
        N("pelaku disebut", 650, 'tampak', col=GOLD),
        A('قَامَ زَيْدٌ', 820, 'tampak', 150, gold=(1,)),
        L("Zaid berdiri.", 935, 'tampak', 48, MUTED, f=IT),
        N("pelaku tersembunyi", 1000, 'lain', col=GOLD),
        A('أَكْتُبُ', 1170, 'lain', 150, x=700, limit=400),
        A('أَنَا', 1170, ('lain', .5), 150, x=330, limit=300, col=GOLD),
        L("saya menulis", 1285, 'lain', 48, MUTED, f=IT),
    ),
    board(
        L("dhamir mustatir", 600, 0, 88, until='ajak'),
        N("kata ganti yang tidak tertulis", 690, 0, 46, until='ajak'),
        A('اقْرَأْ', 760, ('ajak', 0, .3), 240),
        N("siapa pelakunya?", 920, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End("Fi'il madhi: akhiran pelaku")),
]
