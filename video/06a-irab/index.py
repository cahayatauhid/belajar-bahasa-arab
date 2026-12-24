"""Video Pelajaran 6 --- I'rab: Penanda Jabatan Kata.

Tiap fungsi menggambar satu adegan pada detik t (waktu adegan, mulai dari 0).
Angka detik di sini harus cocok dengan waktu mulai ucapan di narasi.md:
letakkan awal ucapan pada saat tidak ada yang sedang bergerak atau memudar.
"""
import math

from gambar import (AR, BD, GOLD, IT, MUTED, NAVY, RG, W, B, IO, N_, R, Scene, bw, cap, centre, gl,
                    glyph, lerp, logo, meaning, mix, pill, right, ring, rrect, text, trans, word)

ZUN, ZAN, BZIN = 'زَيْدٌ', 'زَيْدًا', 'بِزَيْدٍ'
AAN, AUN = 'عَمْرًا', 'عَمْرٌو'
DH = 'ضَرَبَ'

SIZE = (1920, 1080)

SZ = 240   # ukuran kata Arab
YB = 570   # garis dasar kata Arab di adegan kalimat
X_ = [1470, 960, 440]  # tiga posisi kata, dari kanan ke kiri


def s_title(c, t, end):
    logo(c, W / 2, 330, 300, IO(t, .2, end))
    text(c, "I'rab: Penanda Jabatan Kata", W / 2, 650, 116, al=IO(t, .6, end), f=BD)
    text(c, "Pelajaran 6", W / 2, 745, 54, MUTED, IO(t, 1, end), IT)


def s_indo(c, t, end):
    o = 1 - R(t, end - .5, .5)
    cap(c, t, .3, 4.6, "Siapa yang memukul, siapa yang dipukul?")
    cap(c, t, 4.6, 9, [N_("Bahasa Indonesia menandai jabatan lewat "), B("urutan kata")])
    cap(c, t, 9, 12.6, "Tukar kedua namanya\u2026")
    cap(c, t, 12.6, end, [N_("\u2026 dan "), B("maknanya terbalik")])
    xs = [440, 960, 1480]
    y = 560
    u = R(t, 9.8, 1.4)  # kedua nama bertukar tempat
    arc = math.sin(math.pi * u) * 150
    words = [("Zayd", lerp(xs[0], xs[2], u), -arc), ("memukul", xs[1], 0), ("Amr", lerp(xs[2], xs[0], u), arc)]
    for i, (w, x, dy) in enumerate(words):
        a = R(t, .7 + i * .35) * o
        text(c, w, x, y + dy + 20 * (1 - R(t, .7 + i * .35)), 130, MUTED if i == 1 else NAVY, a, RG if i == 1 else BD)
    # kotak jabatan tetap di POSISI, tidak ikut pindah bersama nama
    a = R(t, 4.9) * o
    for x in (xs[0], xs[2]):
        c.set_source_rgba(*NAVY, .35 * a)
        c.set_line_width(3)
        c.set_dash([10, 10])
        rrect(c, x - 215, 420, 430, 210, 18)
        c.stroke()
        c.set_dash([])
    pill(c, "Subjek", xs[0], 715, R(t, 5.2) * o, True)
    pill(c, "Objek", xs[2], 715, R(t, 5.6) * o, False)


def s_arab(c, t, end):
    # 0-23: baca kalimat, sorot penanda, tukar urutan kata; 23-41: tukar penanda
    o = 1 - R(t, end - .5, .5)
    cap(c, t, .3, 4.4, "Kalimat yang sama dalam bahasa Arab, dibaca dari kanan")
    cap(c, t, 4.4, 8.6, [N_("Perhatikan "), B("akhir"), N_(" setiap nama")])
    cap(c, t, 8.6, 13.2, [B("Penanda"), N_(" itulah yang menunjukkan jabatan")])
    cap(c, t, 13.2, 16.8, "Sekarang tukar urutan katanya\u2026")
    cap(c, t, 16.8, 22, [N_("\u2026 dan "), B("maknanya tetap"), N_(": penanda ikut bersama kata")])
    cap(c, t, 22.6, 26.4, "Kembali ke urutan semula")
    cap(c, t, 26.4, 30.4, [N_("Kali ini, tukar "), B("penandanya")])
    cap(c, t, 30.8, 36, [N_("Urutan kata sama, tetapi "), B("maknanya terbalik")])
    cap(c, t, 36, end, [N_("Jadi jabatan dibaca dari "), B("penanda"), N_(", bukan dari urutan")])

    u = R(t, 14, 1.5) - R(t, 23.4, 1.4)  # kedua nama bertukar tempat, lalu kembali
    bump = math.sin(math.pi * max(0, min(1, u)))
    a0, a1, a2 = (R(t, .6 + .5 * i) for i in range(3))
    gl(c, word(DH)[0], right(DH, X_[0], SZ), YB, SZ, NAVY, a0 * o)
    text(c, "dharaba", X_[0], 690, 50, MUTED, a0 * o, IT)
    text(c, "memukul", X_[0], 775, 46, MUTED, a0 * o)

    xz = lerp(X_[1], X_[2], u)
    xa = lerp(X_[2], X_[1], u)
    zb, zs, _, _ = word(ZUN)
    _, zs2, _, _ = word(ZAN)
    ab, as_, _, _ = word(AAN)
    _, as2, wa, _ = word(AUN)
    k = SZ / AR.upm
    # tiap bentuk kata diluruskan pada huruf pertamanya (paling kanan)
    rz = right(ZUN, xz, SZ)
    ra = right(AAN, xa, SZ)
    col = mix(NAVY, GOLD, R(t, 4.9, .6))
    v = R(t, 27.6, 2.0)  # penanda terbang ke kata seberang

    def fly(L1, L2, x1, x2, h, al):
        for (g, gx, gy), (g2, hx, hy) in zip(L1, L2):
            X = lerp(x1 + gx * k, x2 + hx * k, v)
            Y = lerp(YB - gy * k, YB - hy * k, v) - math.sqrt(max(0, math.sin(math.pi * v))) * h
            glyph(c, AR, g if v < .5 else g2, X, Y, SZ, col, al)

    q = 1 - R(t, 27.4, .5)   # label lama menghilang
    q2 = R(t, 29.6, .6)      # label baru muncul
    names = ((xz, -1, zb, zs, rz, "Zayd", "un", "Subjek (fa'il)", True, a1, 9.2),
             (xa, 1, ab, as_, ra, "Amr", "an", "Objek (maf'ul bih)", False, a2, 9.8))
    for x, d, b, sg, rr, stem, suf, tag, sol, al, tt in names:
        c.save()
        sc = 1 - .42 * bump
        c.translate(x, 590 + d * 170 * bump)
        c.scale(sc, sc)
        c.translate(-x, -590)
        gl(c, b, rr, YB, SZ, NAVY, al * o)
        if v <= 0:
            gl(c, sg, rr, YB, SZ, col, al * o)
        trans(c, x, stem, suf, al * o * q)
        pill(c, tag, x, 785, R(t, tt) * o * q, sol)
        c.restore()
    if v > 0:
        # dhammatain: Zayd -> Amr; fathatain beserta alif: Amr -> Zayd
        fly(zs, as2, rz, right(AUN, xa, SZ), 70, a1 * o)
        fly(as_, zs2, ra, right(ZAN, xz, SZ), -250, a2 * o)
    gl(c, wa, right(AUN, xa, SZ), YB, SZ, NAVY, R(t, 29.5, .7) * o)

    # lingkaran sorot pada tanwin (bukan pada alifnya)
    for L, x, s in ((zs, rz, 5.2), (as_, ra, 6.4)):
        if len(L) > 1:
            L = [min(L, key=lambda e: 0 if 'alef' in e[0].lower() or e[0] == 'uni0627' else -1)]
        cx, cy = centre(L, x, YB, SZ)
        ring(c, cx, cy, t, s)

    trans(c, xz, "Zayd", "an", q2 * o)
    trans(c, xa, "Amr", "un", q2 * o)
    pill(c, "Objek (maf'ul bih)", xz, 785, q2 * o, False)
    pill(c, "Subjek (fa'il)", xa, 785, q2 * o, True)
    meaning(c, "\u201cZayd memukul Amr\u201d", R(t, 2.2) * o * q * (1 - .9 * bump))
    meaning(c, "\u201cAmr memukul Zayd\u201d", R(t, 30.8) * o)
    n = IO(t, 31.6, end)
    if n > 0:
        text(c, "Huruf wawu di akhir nama Amr hanya ejaan, tidak dibaca.", W / 2, 1030, 38, MUTED, n, IT)


def s_tiga(c, t, end):
    o = 1 - R(t, end - .5, .5)
    cap(c, t, .3, 4.6, [N_("Satu nama, "), B("tiga jabatan")])
    cap(c, t, 4.6, 12.4, [N_("Inti katanya sama, "), B("penandanya"), N_(" menyesuaikan")])
    cap(c, t, 12.4, end, [N_("Setiap keadaan punya nama: "), B("rafa'"), N_(", "), B("nashb"), N_(", "), B("jarr")])
    forms = [(ZUN, "Zayd", "un", "Subjek", "yang memukul", "Rafa'"),
             (ZAN, "Zayd", "an", "Objek", "yang dipukul", "Nashb"),
             (BZIN, "bi-Zayd", "in", "Setelah kata depan", "dengan Zayd", "Jarr")]
    X = [400, 960, 1520]
    st = [.8, 3.0, 5.2]
    for i, (w, stem, suf, role, sense, state) in enumerate(forms):
        al = R(t, st[i], .8) * o
        if al <= 0:
            continue
        bs, sg, _, _ = word(w)
        ox = 0 if i == 0 else -(1 - R(t, st[i], 1.0)) * 560
        x = X[i] + ox
        r = x + bw(w, SZ) / 2
        gl(c, bs, r, 530, SZ, NAVY, al)
        p = R(t, st[i] + .9, .5) if i else R(t, 1.6, .5)
        gl(c, sg, r, 530 - 40 * (1 - p), SZ, GOLD, al * p)
        trans(c, x, stem, suf, al * p, 735)
        text(c, role, X[i], 802, 52, al=R(t, st[i] + 1.0) * o, f=BD)
        text(c, sense, X[i], 860, 48, al=R(t, st[i] + 1.3) * o)
        pill(c, state, X[i], 930, R(t, 12.8 + i * .5) * o, True, 50)
    text(c, "Di sini penandanya harakat. Bentuk penanda lain dipelajari di Level 2.",
         W / 2, 1035, 40, MUTED, IO(t, 8.2, 14.7), IT)
    text(c, "Keadaan keempat, jazm, khusus untuk fi'il mudhari'.", W / 2, 1035, 40, MUTED, R(t, 14.8) * o, IT)


def s_end(c, t, end):
    text(c, "I'rab", W / 2, 330, 150, al=R(t, .3), f=BD)
    text(c, "perubahan akhir kata yang menandai", W / 2, 460, 72, al=R(t, 1.0))
    text(c, "jabatannya dalam kalimat", W / 2, 550, 72, al=R(t, 1.0))
    a = R(t, 3.2)
    logo(c, W / 2, 770, 190, a)
    text(c, "Berikutnya, Pelajaran 7: Empat Keadaan I'rab", W / 2, 935, 50, al=a)
    text(c, "Cahaya Tauhid  \u00b7  CC BY-SA 4.0", W / 2, 1000, 36, MUTED, a)


# Urutan adegan sama dengan urutan "## Adegan N" di narasi.md.
SCENES = [
    Scene(s_title, 5.5, .2),
    Scene(s_indo, 17, .2),
    Scene(s_arab, 42, .2),
    Scene(s_tiga, 19, .2),
    Scene(s_end, 9, 1.2),
]
