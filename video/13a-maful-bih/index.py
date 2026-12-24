"""Video 13a --- Maf'ul Bih. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 13.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('قَرَأَ', 620, 0, 220),
        L("membaca ... apa?", 800, ('hook', .2), 64, GOLD),
    ),
    board(
        N("tanpa objek", 300, 'lazim', col=GOLD),
        A('قَامَ زَيْدٌ', 470, 'lazim', 140),
        L("Zaid berdiri.", 590, 'lazim', 48, MUTED, f=IT),
        N("menunggu objek", 650, 'butuh', col=GOLD),
        A('قَرَأَ زَيْدٌ', 820, 'butuh', 140),
        L("Zaid membaca ...", 935, 'butuh', 48, MUTED, f=IT),
        N("maf'ul bih: nashb", 1000, 'objek', col=GOLD),
        A('قَرَأَ زَيْدٌ الْكِتَابَ', 1170, 'objek', 130, gold=(2,)),
        L("Zaid membaca kitab.", 1285, 'objek', 48, MUTED, f=IT),
    ),
    board(
        A('كَتَبَ الرَّجُلُ دَرْسًا', 480, 0, 140, gold=(1, 2), until='ajak'),
        L("Lelaki itu menulis sebuah pelajaran.", 600, 0, 50, MUTED, until='ajak', f=IT),
        Q(['الرَّجُلُ', 'دَرْسًا'], 1, ('soal', .5), 'jawab', y=720, arabic=True, out='ajak'),
        A('قَرَأَ الْكِتَابَ زَيْدٌ', 760, ('ajak', 0, .3), 140, gold=(1, 2)),
        N("apakah artinya berubah?", 900, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End('Tamyiz: penjelas yang samar')),
]
