"""Video 06b --- Mu'rab dan Mabni. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 6.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('زَيْدٌ', 620, 0, 170, x=760, limit=400, gold=(0,)),
        A('هَذَا', 620, ('hook', .5), 170, x=320, limit=400),
        N("berganti", 740, 0, 46, x=760),
        N("tetap", 740, ('hook', .5), 46, x=320),
    ),
    board(
        Row(0, 'زَيْدٌ', "pelaku", ('murab', .2), y=300, pitch=165),
        Row(1, 'زَيْدًا', "objek", ('murab', .35), y=300, pitch=165),
        Row(2, 'بِزَيْدٍ', "sesudah harf jarr", ('murab', .5), y=300, pitch=165),
        L("mu'rab: penanda berganti", 860, ('murab', .8), 56, GOLD),
        A('هَذَا', 1080, 'mabni', 170),
        N("pelaku, objek, sesudah harf jarr: bentuknya sama", 1190, ('mabni', .4)),
        L("mabni: bentuk tetap", 1290, ('mabni', .8), 56, GOLD),
    ),
    board(
        Box(320, 260, "Mu'rab", "penanda berganti menurut jabatan", 0),
        Box(620, 260, "Mabni", "bentuk tetap, jabatan tetap ada", 0),
        A('هُوَ', 1140, 'ajak', 170),
        N("berubah, atau tetap?", 1260, 'ajak', 48, GOLD),
    ),
    board(End("Empat keadaan i'rab")),
]
