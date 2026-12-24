"""Video 32a --- Dua Huruf Tambahan. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 32.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('عَلَّمَ', 620, 0, 200),
        L("+ 2 huruf", 800, ('hook', .1), 84, GOLD),
    ),
    board(
        Chg(300, 'عَلَّمَ', 'تَعَلَّمَ', "mengajarkan menjadi belajar", 'ta', ('ta', .5), sign=False),
        Chg(570, 'جَمَعَ', 'اجْتَمَعَ', "mengumpulkan menjadi berkumpul", 'ifta', ('ifta', .5), sign=False),
        Chg(840, 'كَسَرَ', 'انْكَسَرَ', "memecahkan menjadi pecah", 'infa', ('infa', .5), sign=False),
    ),
    board(
        Box(290, 180, "belajar, berusaha", None, 0, until='ajak', arab='تَفَعَّلَ'),
        Box(485, 180, "saling, banyak pelaku", None, ('lima', .2), until='ajak', arab='تَفَاعَلَ'),
        Box(680, 180, "menerima akibat", None, ('lima', .4), until='ajak', arab='اِفْتَعَلَ'),
        Box(875, 180, "terkena pekerjaan", None, ('lima', .6), until='ajak', arab='اِنْفَعَلَ'),
        Box(1070, 180, "warna dan sifat", None, ('lima', .8), until='ajak', arab='اِفْعَلَّ'),
        A('تَكَبَّرَ', 760, ('ajak', 0, .3), 220, col=GOLD),
        N("dari akar yang berarti apa?", 900, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End('Sembilan pola kata kerja')),
]
