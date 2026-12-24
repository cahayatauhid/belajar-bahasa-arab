"""Video 07a --- Empat Keadaan I'rab. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 7.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        Big("4", 860, ('hook', .55)),
        N("keadaan i'rab", 980, ('hook', .6), 60),
    ),
    board(
        Box(290, 235, "Rafa'", "dhammah  \u00b7  pokok kalimat", 'rafa', arab='زَيْدٌ', lit=('rafa', 'nashb')),
        Box(545, 235, "Nashb", "fathah  \u00b7  objek dan keterangan", 'nashb', arab='زَيْدًا', lit=('nashb', 'jarr')),
        Box(800, 235, "Jarr", "kasrah  \u00b7  sesudah harf jarr, kepemilikan", 'jarr', arab='زَيْدٍ', lit=('jarr', 'jazm')),
        Box(1055, 235, "Jazm", "sukun  \u00b7  khusus fi'il mudhari'", 'jazm', arab='لَمْ يَكْتُبْ', lit=('jazm', ('jazm', 1, 5))),
    ),
    board(
        Box(300, 280, "Isim", "rafa'  \u00b7  nashb  \u00b7  jarr", 0),
        Box(620, 280, "Fi'il mudhari'", "rafa'  \u00b7  nashb  \u00b7  jazm", 'fiil'),
        A('زَيْدٌ', 1150, 'ajak', 170, gold=(0,)),
        N("keadaan apa?", 1260, 'ajak', 48, GOLD),
    ),
    board(End('Mubtada dan khabar')),
]
