"""Video 22a --- Bilangan 3 sampai 10. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 22.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        Big("3", 760, 0, 420),
        N("lelaki, atau perempuan?", 900, ('hook', .4), 56),
    ),
    board(
        N("benda laki-laki: bilangan dengan ta marbuthah", 300, 'lk', col=GOLD),
        A('ثَلَاثَةُ رِجَالٍ', 480, 'lk', 160, words=(0,)),
        L("tiga lelaki", 600, 'lk', 50, MUTED, f=IT),
        N("benda perempuan: bilangan tanpa ta marbuthah", 720, 'pr', col=GOLD),
        A('ثَلَاثُ نِسَاءٍ', 900, 'pr', 160, words=(0,)),
        L("tiga perempuan", 1020, 'pr', 50, MUTED, f=IT),
        L("berlaku untuk 3 sampai 10", 1220, 'aturan', 60),
    ),
    board(
        L("tujuh hari", 420, 0, 84, until='ajak'),
        Q(['سَبْعَةُ أَيَّامٍ', 'سَبْعُ أَيَّامٍ'], 0, ('soal', .6), 'jawab', y=540, arabic=True, out='ajak'),
        L("tiga kitab", 700, ('ajak', 0, .3), 84),
        L("?", 920, ('ajak', 0, .3), 220, GOLD),
    ),
    board(End("Tiga keadaan fi'il mudhari'")),
]
