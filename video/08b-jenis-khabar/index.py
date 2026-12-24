"""Video 08b --- Tiga Jenis Khabar. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 8.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('زَيْدٌ', 620, 0, 190),
        L("+ keterangan", 800, ('hook', .2), 72, GOLD),
    ),
    board(
        N("khabar satu kata", 300, 'mufrad', col=GOLD),
        A('اللَّهُ كَرِيمٌ', 470, 'mufrad', 140, words=(1,)),
        L("Allah Maha Mulia.", 590, 'mufrad', 48, MUTED, f=IT),
        N("khabar berupa kalimat", 650, 'jumlah', col=GOLD),
        A('زَيْدٌ أَبُوهُ كَرِيمٌ', 820, 'jumlah', 140, words=(1, 2)),
        L("Zaid, ayahnya mulia.", 935, 'jumlah', 48, MUTED, f=IT),
        N("khabar berupa harf jarr dan isim", 1000, 'syibh', col=GOLD),
        A('الْكِتَابُ عَلَى الطَّاوِلَةِ', 1170, 'syibh', 130, words=(1, 2)),
        L("Kitab itu di atas meja.", 1285, 'syibh', 48, MUTED, f=IT),
    ),
    board(
        A('خَبَرٌ', 520, 0, 200, col=GOLD, until='ajak'),
        L("khabar", 730, 0, 84, until='ajak'),
        N("satu jabatan, tiga bentuk", 810, 0, 44, until='ajak'),
        A('الْحَمْدُ لِلَّهِ', 760, ('ajak', 0, .3), 170),
        N("khabarnya jenis yang mana?", 900, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End("Fa'il: pelaku pekerjaan")),
]
