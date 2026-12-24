"""Video 27a --- Dhamir yang Menempel. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 27. Suara tidak membacakan ayat.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('كِتَابُهُ', 520, 0, 150, tail=1),
        L("kitabnya", 645, 0, 54, MUTED, f=IT),
        A('كِتَابُكَ', 820, ('hook', .15), 150, tail=1),
        L("kitabmu", 945, ('hook', .15), 54, MUTED, f=IT),
        A('كِتَابِي', 1120, ('hook', .3), 150, tail=1),
        L("kitabku", 1245, ('hook', .3), 54, MUTED, f=IT),
    ),
    board(
        N("pada isim: kepemilikan", 295, 'isim', col=GOLD),
        A('كِتَابُهُ', 470, 'isim', 150, tail=1),
        L("kitabnya", 595, 'isim', 48, MUTED, f=IT),
        N("pada fi'il: objek", 665, 'fiil', col=GOLD),
        A('ضَرَبَهُ', 835, 'fiil', 150, tail=1),
        L("ia memukulnya", 955, 'fiil', 48, MUTED, f=IT),
        N("sesudah harf jarr", 1030, 'harf', col=GOLD),
        A('بِهِ', 1190, 'harf', 150, tail=1),
        L("dengannya", 1310, 'harf', 48, MUTED, f=IT),
    ),
    board(
        A('رَبَّنَا', 480, 0, 200, tail=2, until='ajak'),
        Q(["Tuhanku", "Tuhan kami", "Tuhan mereka"], 1, ('soal', .5), 'jawab', y=640, out='ajak'),
        A('إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ', 760, ('ajak', 0, .3), 130),
        N("QS Al-Fatihah: 5", 870, ('ajak', 0, .3), 38),
        N("mana kata gantinya?", 960, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End("Fi'il madhi: akhiran pelaku")),
]
