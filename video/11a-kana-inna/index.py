"""Video 11a --- Kana dan Inna. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 11 dan 14.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

ASAL = 'زَيْدٌ قَائِمٌ'

SCENES = [
    board(
        A(ASAL, 700, 0, 170, gold=(0, 1)),
        L("+ 1 kata", 900, ('hook', .3), 84, GOLD),
    ),
    board(
        N("kalimat asal", 295, 0),
        A(ASAL, 470, 0, 150, gold=(0, 1)),
        L("Zaid berdiri.", 600, 0, 50, MUTED, f=IT),
        N("kana masuk: kata kedua menjadi nashb", 745, 'kana', col=GOLD),
        A('كَانَ زَيْدٌ قَائِمًا', 920, 'kana', 150, gold=(1, 2), words=(0,)),
        L("Zaid dahulu berdiri.", 1055, 'artikana', 50, MUTED, f=IT),
    ),
    board(
        N("kalimat asal", 295, 0),
        A(ASAL, 470, 0, 150, gold=(0, 1)),
        L("Zaid berdiri.", 600, 0, 50, MUTED, f=IT),
        N("inna masuk: kata pertama menjadi nashb", 745, 'inna', col=GOLD),
        A('إِنَّ زَيْدًا قَائِمٌ', 920, 'inna', 150, gold=(1, 2), words=(0,)),
        L("Sungguh, Zaid berdiri.", 1055, 'artiinna', 50, MUTED, f=IT),
        N("kana: kata kedua berubah  \u00b7  inna: kata pertama berubah", 1220, 'canda', 38),
    ),
    board(
        L("Sungguh Allah Maha Pengampun", 420, 0, 60, until='ajak'),
        Q(['إِنَّ اللَّهَ غَفُورٌ', 'إِنَّ اللَّهُ غَفُورٌ'], 0, ('soal', .4), 'jawab', y=540, arabic=True, out='ajak'),
        A('إِنَّ', 760, ('ajak', 0, .3), 300, col=GOLD),
        N("ayat yang diawali inna?", 980, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End("Tabi': kata yang mengikuti")),
]
