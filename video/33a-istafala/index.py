"""Video 33a --- Istaf'ala dan Peta Wazan. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 33.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('اسْتَغْفَرَ', 660, 0, 190, head=3),
        N("alif, sin, ta: meminta", 800, ('hook', .5), 50, GOLD),
    ),
    board(
        Chg(330, 'غَفَرَ', 'اسْتَغْفَرَ', "mengampuni menjadi memohon ampun", 'ghafara', 'ista', sign=False),
        A('اسْتَعَانَ', 860, 'lain', 160, head=3),
        L("memohon pertolongan", 980, 'lain', 50, MUTED, f=IT),
        N("pola istaf'ala: meminta", 1120, 'lain', col=GOLD),
    ),
    board(
        Row(0, 'عَلِمَ', "mengetahui", 0, y=300, pitch=170, sign=False),
        Row(1, 'أَعْلَمَ', "memberitahu", ('peta', .35), y=300, pitch=170, sign=False),
        Row(2, 'عَلَّمَ', "mengajarkan", ('peta', .5), y=300, pitch=170, sign=False),
        Row(3, 'تَعَلَّمَ', "belajar", ('peta', .65), y=300, pitch=170, sign=False),
        Row(4, 'اسْتَعْلَمَ', "meminta keterangan", ('peta', .8), y=300, pitch=170, sign=False),
        A('نَسْتَعِينُ', 1310, 'ajak', 115, col=GOLD),
    ),
    board(End('Lanjutkan di buku Level 1')),
]
