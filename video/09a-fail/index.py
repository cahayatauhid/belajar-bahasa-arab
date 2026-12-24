"""Video 09a --- Fa'il, dan Bedanya dengan Mubtada. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 9.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        L("Zaid berdiri.", 560, 0, 96),
        A('زَيْدٌ قَائِمٌ', 820, ('hook', .35), 150),
        A('قَامَ زَيْدٌ', 1080, ('hook', .6), 150),
    ),
    board(
        N("nama di depan", 295, 0),
        A('زَيْدٌ قَائِمٌ', 470, 0, 150, gold=(0,)),
        L("mubtada", 605, ('depan', .4), 68, GOLD),
        N("nama sesudah fi'il", 725, 'belakang'),
        A('قَامَ زَيْدٌ', 900, 'belakang', 150, gold=(1,)),
        L("fa'il", 1035, ('belakang', .4), 68, GOLD),
        N("jabatan berbeda, keduanya rafa'", 1200, 'sama', col=GOLD),
    ),
    board(
        Chg(400, 'قَامَ', 'قَامَتْ', "pelaku perempuan: fi'il mendapat ta", 0, ('perempuan', .5), sign=False),
        A('قَامَتْ فَاطِمَةُ', 900, ('perempuan', .6), 160),
        L("Fatimah berdiri.", 1020, ('perempuan', .6), 54, MUTED, f=IT),
    ),
    board(
        A('كَتَبَ الطَّالِبُ الدَّرْسَ', 480, 0, 130, gold=(1, 2), until='ajak'),
        L("Murid itu menulis pelajaran.", 600, 0, 54, MUTED, until='ajak', f=IT),
        Q(['الطَّالِبُ', 'الدَّرْسَ'], 0, ('soal', .5), 'jawab', y=720, arabic=True, out='ajak'),
        A('قَالَ رَسُولُ اللَّهِ', 760, ('ajak', 0, .3), 150),
        N("siapa pelakunya?", 900, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End('Dari aktif ke pasif')),
]
