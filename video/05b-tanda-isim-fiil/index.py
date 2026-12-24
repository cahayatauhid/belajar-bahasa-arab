"""Video 05b --- Tanda Pengenal Isim dan Fi'il. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 5.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('رَجُلٌ', 620, 0, 170, x=760, limit=400),
        A('كَتَبَ', 620, 0, 170, x=320, limit=400),
        L("isim atau fi'il?", 840, ('hook', .1), 64, GOLD),
    ),
    board(
        N("alif-lam di depan", 300, 'al', col=GOLD),
        A('الرَّجُلُ', 470, 'al', 140, head=2),
        L("lelaki itu", 590, 'al', 48, MUTED, f=IT),
        N("tanwin di akhir", 650, 'tanwin', col=GOLD),
        A('رَجُلٌ', 820, 'tanwin', 140, gold=(0,)),
        L("seorang lelaki", 935, 'tanwin', 48, MUTED, f=IT),
        N("harf jarr di depannya", 1000, 'jarr', col=GOLD),
        A('مِنْ رَجُلٍ', 1170, 'jarr', 140, words=(0,)),
        L("dari seorang lelaki", 1285, 'jarr', 48, MUTED, f=IT),
    ),
    board(
        N("qad di depannya", 300, 'qad', col=GOLD, until='ajak'),
        A('قَدْ كَتَبَ', 470, 'qad', 140, words=(0,), until='ajak'),
        L("sungguh telah menulis", 590, 'qad', 48, MUTED, until='ajak', f=IT),
        N("awalan sin", 650, 'sin', col=GOLD, until='ajak'),
        A('سَيَكْتُبُ', 820, 'sin', 140, head=1, until='ajak'),
        L("akan menulis", 935, 'sin', 48, MUTED, until='ajak', f=IT),
        A('الْحَمْدُ', 760, ('ajak', 0, .3), 200, head=2),
        N("isim, atau fi'il?", 900, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End("I'rab: penanda jabatan kata")),
]
