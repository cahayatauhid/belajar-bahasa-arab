"""Video 15a --- Hal, dan Bedanya dengan Na'at. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 15. Pasangan kalimat pembanding disusun dari kosakata pelajaran itu; perlu diperiksa pengajar.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

NAAT = 'جَاءَ الرَّجُلُ الرَّاكِبُ'
HAL = 'جَاءَ الرَّجُلُ رَاكِبًا'

SCENES = [
    board(
        A(NAAT, 600, 0, 140, gold=(2,)),
        A(HAL, 950, ('hook', .4), 140, gold=(2,)),
    ),
    board(
        N("siapa yang datang?", 300, 0, col=GOLD),
        A(NAAT, 470, 0, 140, gold=(1, 2)),
        L("Lelaki yang menunggang itu datang.", 580, 0, 46, MUTED, f=IT),
        N("sifat: mengikuti kata sebelumnya", 650, ('naat', .5)),
        N("bagaimana ia datang?", 800, 'hal', col=GOLD),
        A(HAL, 970, 'hal', 140, gold=(1, 2)),
        L("Lelaki itu datang dengan menunggang.", 1080, 'hal', 46, MUTED, f=IT),
        N("hal: selalu nashb, tanpa alif-lam", 1150, ('hal', .5)),
        L("hal", 1290, 'nama', 80, GOLD),
    ),
    board(
        L("Murid itu pergi dengan tergesa-gesa", 420, 0, 54, until='ajak'),
        Q(['ذَهَبَ الطَّالِبُ مُسْرِعًا', 'ذَهَبَ الطَّالِبُ الْمُسْرِعُ'], 0, ('soal', .4), 'jawab', y=540, arabic=True, out='ajak'),
        A('حَالٌ', 760, ('ajak', 0, .3), 260, col=GOLD),
        N("dalam keadaan apa?", 900, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End('Tamyiz: penjelas yang samar')),
]
