"""Video 34a --- Satu Akar, Banyak Kata. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 34 (mashdar, ism fa'il, ism maf'ul).
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('كَتَبَ', 620, 0, 200),
        L("1 kata kerja", 760, 0, 60),
        L("3 kata benda", 960, ('hook', .5), 96, GOLD),
    ),
    board(
        Row(0, 'كَتَبَ', "menulis", 'fiil', y=360, pitch=190, sign=False),
        Row(1, 'كِتَابَةٌ', "kegiatan menulis", 'mashdar', y=360, pitch=190, sign=False, lit=('mashdar', .5)),
        Row(2, 'كَاتِبٌ', "penulis", 'fail', y=360, pitch=190, sign=False, lit=('fail', .5)),
        Row(3, 'مَكْتُوبٌ', "yang ditulis", 'maful', y=360, pitch=190, sign=False, lit=('maful', .5)),
        N("mashdar  \u00b7  ism fa'il  \u00b7  ism maf'ul", 1220, ('maful', .6), 44),
    ),
    board(
        Row(0, 'عَلِمَ', "mengetahui", 0, y=330, pitch=180, sign=False),
        Row(1, 'عِلْمٌ', "ilmu", ('lain', .5), y=330, pitch=180, sign=False),
        Row(2, 'عَالِمٌ', "alim", ('lain', .7), y=330, pitch=180, sign=False),
        Row(3, 'مَعْلُومٌ', "maklum", ('lain', .85), y=330, pitch=180, sign=False),
        A('مُعَلِّمٌ', 1250, 'ajak', 140, col=GOLD),
        N("guru: dari akar yang mana?", 1345, 'ajak', 44, GOLD),
    ),
    board(End('Lanjutkan di buku Level 1')),
]
