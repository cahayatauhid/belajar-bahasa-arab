"""Video 04b --- Kalam dan Kalimah. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 4.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        L("Zaid", 560, 0, 96),
        L("Zaid berdiri", 760, ('hook', .3), 96),
        L("apabila Zaid berdiri", 960, ('hook', .6), 84),
        N("mana yang kalimat?", 1090, ('hook', .7), 48, GOLD),
    ),
    board(
        N("kalimah: satu kata", 300, 'satu', col=GOLD),
        A('زَيْدٌ', 470, 'satu', 140),
        L("Zaid", 590, 'satu', 48, MUTED, f=IT),
        N("kalam: tersusun, makna utuh", 650, 'dua', col=GOLD),
        A('قَامَ زَيْدٌ', 820, 'dua', 140),
        L("Zaid berdiri.", 935, 'dua', 48, MUTED, f=IT),
        N("bukan kalam: makna menggantung", 1000, 'gantung'),
        A('إِذَا قَامَ زَيْدٌ', 1170, 'gantung', 140),
        L("apabila Zaid berdiri ...", 1285, 'gantung', 48, MUTED, f=IT),
    ),
    board(
        Box(320, 260, "tersusun", "minimal dua kata", ('syarat', .4)),
        Box(620, 260, "makna utuh", "pendengar tidak menunggu lanjutan", ('syarat', .7)),
        A('قَامَ زَيْدٌ', 1140, 'ajak', 150),
        N("kalam, atau kalimah?", 1260, 'ajak', 48, GOLD),
    ),
    board(End("Tanda pengenal isim dan fi'il")),
]
