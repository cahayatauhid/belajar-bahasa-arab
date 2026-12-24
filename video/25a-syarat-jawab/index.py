"""Video 25a --- Syarat dan Jawab. Tegak, mengalir mengikuti suara.

Sumber isi: textbook Pelajaran 25. Suara tidak membacakan ayat.
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, RG
from tegak import SIZE, A, Big, Box, Chg, End, L, N, Q, Row, board  # noqa: F401

IN = 'إِنْ تَدْرُسْ تَنْجَحْ'
MAN = 'مَنْ يَجْتَهِدْ يَنْجَحْ'
TALAQ = 'مَنْ يَتَّقِ اللَّهَ يَجْعَلْ لَهُ مَخْرَجًا'

SCENES = [
    board(
        A('إِنْ', 700, 0, 300, col=GOLD),
        N("jika", 840, 0, 60),
    ),
    board(
        A(IN, 560, 0, 170, words=(0,), gold=(1, 2)),
        L("Jika engkau belajar, engkau berhasil.", 690, 'dua', 50, MUTED, f=IT),
        Box(820, 200, "syarat", "kata kerja pertama: sukun", 'nama'),
        Box(1040, 200, "jawab", "kata kerja kedua: sukun", ('nama', .5)),
    ),
    board(
        A(MAN, 520, 0, 160, words=(0,), gold=(1, 2)),
        L("Siapa yang bersungguh-sungguh, ia berhasil.", 640, 'arti', 48, MUTED, f=IT),
        A(TALAQ, 1000, 'ajak', 110, words=(0,)),
        N("QS At-Talaq: 2", 1090, 'ajak', 38),
        N("mana syarat, mana jawabnya?", 1180, 'ajak', 48, GOLD),
    ),
    board(End('Empat belas dhamir')),
]
