"""Video 12b --- Empat Jenis Tabi'. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 12. Suara tidak membacakan ayat.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        Big("4", 860, ('hook', .05)),
        N("jenis tabi'", 980, ('hook', .1), 60),
    ),
    board(
        N("na'at: sifat", 275, 'naat', col=GOLD),
        A('جَاءَ الرَّجُلُ الْكَرِيمُ', 430, 'naat', 115, words=(2,)),
        N("athaf: sambungan", 532, 'athaf', col=GOLD),
        A('جَاءَ زَيْدٌ وَعَمْرٌو', 685, 'athaf', 115, words=(2,)),
        N("badal: pengganti", 787, 'badal', col=GOLD),
        A('جَاءَ أَخُوكَ زَيْدٌ', 940, 'badal', 115, words=(2,)),
        N("taukid: penegasan", 1042, 'taukid', col=GOLD),
        A('جَاءَ زَيْدٌ نَفْسُهُ', 1195, 'taukid', 115, words=(2,)),
    ),
    board(
        L("mengikuti penanda kata sebelumnya", 520, 0, 56, until='ajak'),
        A('اهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ', 760, ('ajak', 0, .3), 130, gold=(1, 2)),
        N("QS Al-Fatihah: 6", 870, ('ajak', 0, .3), 38),
        N("kata mana yang mengikuti?", 960, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End("Maf'ul bih: objek")),
]
