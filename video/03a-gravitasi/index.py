"""Video 03a --- Al-Qur'an dan Kaidah Bahasa Arab. Tegak, mengalir mengikuti suara.

Sumber isi: textbook/pelajaran-03 (perumpamaan gravitasi dan hukum gravitasi).
"""
from gambar import BD, BG, GOLD, IT, MUTED, NAVY, R, lerp, mix, pill, text
from tegak import SIZE, W, closing, frame_box, latin, note, panel, tick  # noqa: F401

FORMULA = "F = G \u00b7 m\u2081m\u2082 / r\u00b2"
FORMULA_PLAIN = "F = G \u00b7 mM / r\u00b2"


def apple(c, x, y, r, al):
    if al <= .004:
        return
    c.new_path()
    c.arc(x, y, r, 0, 7)
    c.set_source_rgba(*GOLD, al)
    c.fill()
    c.set_source_rgba(*NAVY, al)
    c.set_line_width(r * .14)
    c.move_to(x, y - r * .9)
    c.curve_to(x, y - r * 1.3, x + r * .2, y - r * 1.45, x + r * .35, y - r * 1.5)
    c.stroke()


def falling(c, t, x, top, ground, r, al, period=1.6):
    """Apel jatuh berulang dari top ke ground, dipercepat seperti benda jatuh."""
    u = (t % period) / period
    drop = min(1, (u / .62) ** 2)
    apple(c, x, lerp(top, ground - r, drop), r, al * (1 - R(u, .85, .15)))
    c.set_source_rgba(*NAVY, al)
    c.set_line_width(5)
    c.move_to(x - 170, ground)
    c.line_to(x + 170, ground)
    c.stroke()


def branch(c, x, y, al):
    c.set_source_rgba(*NAVY, al)
    c.set_line_width(12)
    c.move_to(x - 330, y - 40)
    c.curve_to(x - 150, y - 70, x, y - 30, x + 120, y - 60)
    c.stroke()


def s_pembuka(c, t, K):
    branch(c, W / 2, 400, R(t, 0, .4))
    falling(c, t, W / 2, 400, 1100, 60, R(t, 0, .4), 1.5)
    f = R(t, K.at('hook', .6), .4)
    latin(c, FORMULA_PLAIN, 1250, 80, f, MUTED, IT)


def pair(c, t, top, bottom, a_top, a_bottom, a_link, link_label):
    """Dua kartu bertumpuk: kenyataan di atas, rumusan di bawah."""
    title, sub = top
    panel(c, 90, 300, 900, 380, a_top, NAVY, 1)
    latin(c, title, 420, 92, a_top, BG, BD, limit=800)
    latin(c, sub, 500, 48, a_top, mix(BG, GOLD, .8), IT, limit=800)
    title, sub = bottom
    panel(c, 90, 860, 900, 380, a_bottom, NAVY, .06)
    frame_box(c, 90, 860, 900, 380, a_bottom)
    latin(c, title, 980, 84, a_bottom, f=BD, limit=800)
    latin(c, sub, 1060, 48, a_bottom, GOLD, IT, limit=800)
    if a_link > 0:
        c.set_source_rgba(*GOLD, a_link)
        c.set_line_width(6)
        c.move_to(W / 2, 700)
        c.line_to(W / 2, lerp(700, 836, a_link))
        c.stroke()
        c.move_to(W / 2 - 18, 812)
        c.line_to(W / 2, 840)
        c.line_to(W / 2 + 18, 812)
        c.set_source_rgba(*GOLD, R(a_link, .8, .2))
        c.stroke()
        text(c, link_label, W / 2 + 40, 785, 40, MUTED, a_link, IT, an=0)


def s_gravitasi(c, t, K):
    a = R(t, 0, .4)
    b = R(t, K.s('rumus'), .4)
    pair(c, t, ("Gravitasi", "kenyataan alam"), ("Hukum gravitasi", "rumusan manusia"),
         a, b, R(t, K.at('rumus', .5), .6), "diamati")
    apple(c, W / 2, 610, 34, a)
    latin(c, FORMULA_PLAIN, 1170, 58, b, MUTED, IT)


def s_bahasa(c, t, K):
    a = R(t, 0, .4)
    b = R(t, K.s('kaidah'), .4)
    pair(c, t, ("Bahasa Arab", "kenyataan bahasa"), ("Kaidah nahwu", "rumusan ulama"),
         a, b, R(t, K.at('kaidah', .3), .6), "diamati")
    for i, (name, at) in enumerate([("Al-Qur'an", .45), ("Hadits", .62), ("Syair Arab", .78)]):
        s = R(t, K.at('arab', at), .3)
        latin(c, name, 615, 46, a * s, mix(BG, GOLD, s), BD, x=250 + i * 290, limit=260)
    latin(c, "Khalil bin Ahmad  \u00b7  Sibawaih  \u00b7  generasi sesudahnya", 1170, 38, b, MUTED, IT, limit=800)


def s_akibat(c, t, K):
    a = R(t, 0, .4)
    b = R(t, K.s('periksa'), .4)
    panel(c, 90, 300, 900, 300, a, NAVY, 1)
    latin(c, "Al-Qur'an", 420, 92, a, BG, BD)
    latin(c, "sumber kaidah", 500, 48, a, mix(BG, GOLD, .8), IT)
    tick(c, 900, 380, 40, b)
    panel(c, 90, 680, 900, 300, a, NAVY, .06)
    frame_box(c, 90, 680, 900, 300, a, lerp_col(b), dash=b > .5)
    latin(c, "Kaidah", 800, 84, a, f=BD)
    latin(c, "rumusan, bisa disempurnakan", 880, 48, a, GOLD, IT)
    note(c, "yang diperiksa: rumusan dan pemahaman kita", 1050, b, 42, GOLD)
    falling(c, t, W / 2, 1150, 1350, 28, R(t, K.s('canda'), .3), 1.2)


def lerp_col(u):
    return mix(NAVY, GOLD, u)


def s_penutup(c, t, K):
    closing(c, t, 0, K.s('next'), "Huruf yang berubah bentuk")


SCENES = [s_pembuka, s_gravitasi, s_bahasa, s_akibat, s_penutup]
