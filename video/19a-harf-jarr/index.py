"""Video 19a --- Harf Jarr. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 19.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        L("dari  \u00b7  ke  \u00b7  di dalam  \u00b7  di atas", 680, 0, 64),
        A('مِنْ إِلَى فِي عَلَى', 950, ('hook', .35), 150, col=GOLD),
    ),
    board(
        Row(0, 'مِنَ الْبَيْتِ', "dari rumah", 'min', lit='kasrah', y=380, pitch=200, sign=1),
        Row(1, 'إِلَى الْمَسْجِدِ', "ke masjid", 'ila', lit='kasrah', y=380, pitch=200, sign=1),
        Row(2, 'فِي الْبَيْتِ', "di dalam rumah", 'fi', lit='kasrah', y=380, pitch=200, sign=1),
        Row(3, 'عَلَى الطَّاوِلَةِ', "di atas meja", 'ala', lit='kasrah', y=380, pitch=200, sign=1),
        N("isim sesudah harf jarr: selalu kasrah", 1260, 'kasrah', col=GOLD),
    ),
    board(
        A('حَرْفُ الجَرِّ', 520, 0, 150, col=GOLD, until='soal'),
        L("harf jarr", 660, 0, 80, until='soal'),
        N("menarik isim sesudahnya ke keadaan jarr", 740, 0, until='soal'),
        L("ke masjid", 420, 'soal', 84, until='ajak'),
        Q(['إِلَى الْمَسْجِدُ', 'إِلَى الْمَسْجِدِ'], 1, ('soal', .5), 'jawab', y=540, arabic=True, out='ajak'),
        A('بِسْمِ اللَّهِ', 760, ('ajak', 0, .3), 200),
        N("mana kata depannya?", 950, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End('Idhafah: dua kata, satu makna')),
]
