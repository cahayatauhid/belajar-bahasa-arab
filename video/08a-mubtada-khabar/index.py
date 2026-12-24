"""Video 08a --- Mubtada dan Khabar. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 8.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        L("Zaid berdiri.", 600, 0, 96),
        A('زَيْدٌ قَائِمٌ', 900, ('hook', .45), 170),
        N("dua isim, tanpa fi'il", 1020, ('hook', .7), 48, GOLD),
    ),
    board(
        A('زَيْدٌ قَائِمٌ', 480, 0, 160, gold=(0, 1)),
        L("Zaid berdiri.", 600, ('contoh', .5), 54, MUTED, f=IT),
        Row(0, 'زَيْدٌ', "mubtada", 'mubtada', lit='rafa'),
        Row(1, 'قَائِمٌ', "khabar", 'khabar', lit='rafa'),
        N("mubtada: yang dibicarakan", 1100, 'mubtada'),
        N("khabar: keterangan tentangnya", 1160, 'khabar'),
        N("keduanya rafa', penandanya dhammah", 1260, 'rafa', col=GOLD),
    ),
    board(
        A('الرَّجُلُ كَرِيمٌ', 480, 0, 150),
        L("Lelaki itu mulia.", 600, 0, 54, MUTED, f=IT),
        A('الْفَتَاةُ كَرِيمَةٌ', 900, ('ganti', .5), 150, until='ikut'),
        A('الْفَتَاةُ كَرِيمَةٌ', 900, 'ikut', 150, words=(1,)),
        L("Anak perempuan itu mulia.", 1020, ('ganti', .5), 54, MUTED, f=IT),
        N("khabar mengikuti jenis mubtada", 1180, 'ikut', col=GOLD),
    ),
    board(
        A('اللَّهُ كَرِيمٌ', 480, 0, 160, until='ajak'),
        L("Allah Maha Mulia.", 600, 0, 54, MUTED, until='ajak', f=IT),
        Q(['اللَّهُ', 'كَرِيمٌ'], 1, ('soal', .5), 'jawab', y=720, arabic=True, out='ajak'),
        A('الْحَمْدُ لِلَّهِ', 760, ('ajak', 0, .3), 170),
        N("mana yang dibicarakan?", 900, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End("Fa'il: pelaku pekerjaan")),
]
