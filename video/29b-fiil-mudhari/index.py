"""Video 29b --- Fi'il Mudhari': Awalan dan Akhiran. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 23 dan 29 (tabel tashrif mudhari' yaktubu). Suara tidak membacakan ayat.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

SCENES = [
    board(
        A('كَتَبَ', 600, 0, 180, until=('hook', .5)),
        A('يَكْتُبُ', 600, ('hook', .5), 180, head=1),
        N("lampau: penanda di belakang", 720, 0, 44, until=('hook', .5)),
        N("kini: penanda di depan", 720, ('hook', .5), 44, GOLD),
    ),
    board(
        Row(0, 'يَكْتُبُ', "ia menulis", 'dia', y=360, pitch=190, head=1),
        Row(1, 'أَكْتُبُ', "saya menulis", 'saya', y=360, pitch=190, head=1),
        Row(2, 'تَكْتُبُ', "engkau menulis", 'engkau', y=360, pitch=190, head=1),
        Row(3, 'نَكْتُبُ', "kami menulis", 'kami', y=360, pitch=190, head=1),
        N("empat awalan: ya, alif, ta, nun", 1220, 'empat', col=GOLD),
    ),
    board(
        A('يَكْتُبُونَ', 480, 0, 180, head=1, tail=2, until='soal'),
        L("mereka menulis", 600, 0, 54, MUTED, until='soal', f=IT),
        A('نَعْبُدُ', 480, 'soal', 200, head=1, until='ajak'),
        Q(["saya", "kami", "mereka"], 1, ('soal', .5), 'jawab', y=640, out='ajak'),
        A('نَسْتَعِينُ', 760, ('ajak', 0, .3), 200, head=1),
        N("siapa pelakunya?", 900, ('ajak', 0, .3), 48, GOLD),
    ),
    board(End("Fi'il amr: kata perintah")),
]
