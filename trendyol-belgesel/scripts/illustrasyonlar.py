"""Trendyol belgeseli: yapay zeka görseli olmayan 12 sahne için özgün, düz vektör illüstrasyonlar çizer.

Çıktı: visuals/ciz/sahne_XX.png (1920x1080). Hepsi bu betikle sıfırdan çizilir; dış görsel,
logo ya da gerçek kişi yüzü yoktur. visuals/ai/sahne_XX.png varsa kurgu onu tercih eder.

    python scripts/illustrasyonlar.py          # hepsi
    python scripts/illustrasyonlar.py 3 30     # yalnız bu sahneler
"""
import math
import random
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import (Circle, Ellipse, FancyBboxPatch, Polygon,  # noqa: E402
                                Rectangle, Wedge)

from ortak import KOK  # noqa: E402

HEDEF = KOK / "visuals" / "ciz"
GECE = "#0F1A2B"
LACIVERT = "#1B2A41"
LACIVERT2 = "#2C3E5C"
LACIVERT3 = "#3D5478"
AMBER = "#F2A541"
AMBER2 = "#F7C873"
TURUNCU = "#E0573B"
KREM = "#F4EDE1"
GRI = "#8A97AB"
MAVI = "#4F7CAC"


def tuval(ust=GECE, alt=LACIVERT):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1920)
    ax.set_ylim(0, 1080)
    ax.axis("off")
    gradyan(ax, ust, alt)
    return fig, ax


def gradyan(ax, ust, alt, y0=0, y1=1080, z=0):
    c1, c2 = np.array(matplotlib.colors.to_rgb(alt)), np.array(matplotlib.colors.to_rgb(ust))
    g = np.linspace(0, 1, 256)[:, None, None] * (c2 - c1) + c1
    ax.imshow(g, extent=(0, 1920, y0, y1), origin="lower", aspect="auto", zorder=z)


def grenle(ax, yogunluk=0.035):
    rng = np.random.default_rng(7)
    gurultu = rng.normal(0, 1, (270, 480))
    ax.imshow(gurultu, extent=(0, 1920, 0, 1080), cmap="gray", alpha=yogunluk, zorder=50,
              aspect="auto", interpolation="bilinear")


def kaydet(fig, ax, no):
    grenle(ax)
    HEDEF.mkdir(parents=True, exist_ok=True)
    yol = HEDEF / (f"sahne_{no:02d}.png" if isinstance(no, int) else f"{no}.png")
    fig.savefig(yol, dpi=100)
    plt.close(fig)
    print(f"  {yol.relative_to(KOK)}")


def poly(ax, pts, renk, z=2, alpha=1.0, **kw):
    ax.add_patch(Polygon(pts, closed=True, fc=renk, ec="none", zorder=z, alpha=alpha, **kw))


def kutu(ax, x, y, w, h, renk, z=2, r=0, alpha=1.0, ec="none", lw=0):
    if r:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                    fc=renk, ec=ec, lw=lw, zorder=z, alpha=alpha))
    else:
        ax.add_patch(Rectangle((x, y), w, h, fc=renk, ec=ec, lw=lw, zorder=z, alpha=alpha))


def silüet_sehir(ax, taban, renk, z=3, kubbeli=True, tohum=3, yukseklik=1.0):
    """Genel bir şehir silüeti; kubbe ve ince kuleler İstanbul havası verir (gerçek bina değil)."""
    rnd = random.Random(tohum)
    x = 0
    while x < 1920:
        w = rnd.randint(50, 130)
        h = rnd.randint(40, 160) * yukseklik
        kutu(ax, x, taban, w, h, renk, z)
        x += w + rnd.randint(-10, 8)
    if kubbeli:
        for cx, r in ((520, 110), (1380, 90), (980, 70)):
            r *= yukseklik
            ax.add_patch(Wedge((cx, taban + 90 * yukseklik), r, 0, 180, fc=renk, ec="none", zorder=z))
            kutu(ax, cx - r, taban, 2 * r, 90 * yukseklik, renk, z)
            for dx in (-r - 40, r + 30):
                kutu(ax, cx + dx, taban, 12, 300 * yukseklik, renk, z)
                poly(ax, [(cx + dx - 2, taban + 300 * yukseklik), (cx + dx + 14, taban + 300 * yukseklik),
                          (cx + dx + 6, taban + 345 * yukseklik)], renk, z)


def motor(ax, x, y, s=1.0, renk=LACIVERT2, govde=GECE, kask=AMBER, kutu_renk=AMBER, z=6, yon=1,
          arkadan=False):
    """Sade bir kurye motosikleti ve sürücüsü (yüz yok)."""
    def P(px, py):
        return (x + yon * px * s, y + py * s)
    if arkadan:
        ax.add_patch(Ellipse(P(0, 18), 46 * s, 70 * s, fc=GECE, zorder=z))
        poly(ax, [P(-60, 60), P(60, 60), P(45, 190), P(-45, 190)], govde, z + 1)
        kutu(ax, x - 55 * s, y + 160 * s, 110 * s, 95 * s, kutu_renk, z + 2, r=8 * s)
        ax.add_patch(Circle(P(0, 290), 34 * s, fc=kask, zorder=z + 3))
        kutu(ax, x - 85 * s, y + 175 * s, 30 * s, 10 * s, renk, z + 1)
        kutu(ax, x + 55 * s, y + 175 * s, 30 * s, 10 * s, renk, z + 1)
        ax.add_patch(Circle(P(0, 70), 9 * s, fc=TURUNCU, zorder=z + 4))
        return
    for wx in (-70, 75):
        ax.add_patch(Circle(P(wx, 0), 32 * s, fc=GECE, zorder=z))
        ax.add_patch(Circle(P(wx, 0), 13 * s, fc=renk, zorder=z + 1))
    poly(ax, [P(-95, 20), P(40, 20), P(95, 60), P(90, 85), P(20, 70), P(-100, 60)], renk, z + 1)
    poly(ax, [P(70, 70), P(95, 165), P(80, 168), P(55, 75)], renk, z + 1)
    kutu(ax, *P(-130 if yon == 1 else 40, 70), 90 * s, 80 * s, kutu_renk, z + 2, r=8 * s)
    poly(ax, [P(-30, 70), P(30, 75), P(40, 170), P(-10, 175)], govde, z + 3)
    poly(ax, [P(20, 150), P(85, 160), P(80, 140), P(25, 128)], govde, z + 3)
    poly(ax, [P(0, 75), P(55, 80), P(70, 30), P(55, 28), P(40, 65), P(5, 60)], govde, z + 3)
    ax.add_patch(Circle(P(15, 200), 30 * s, fc=kask, zorder=z + 4))
    ax.add_patch(Circle(P(98, 150), 8 * s, fc=AMBER2, zorder=z + 4))


def isik_hunisi(ax, x, y, w, h, renk=AMBER2, alpha=0.12, z=2):
    poly(ax, [(x, y), (x - w / 2, y - h), (x + w / 2, y - h)], renk, z, alpha=alpha)


def sokak_lambasi(ax, x, taban, h=520, z=3, isik=True):
    kutu(ax, x, taban, 10, h, GECE, z)
    kutu(ax, x - 40, taban + h, 60, 10, GECE, z)
    if isik:
        ax.add_patch(Circle((x - 30, taban + h - 6), 10, fc=AMBER2, zorder=z + 1))
        isik_hunisi(ax, x - 30, taban + h - 10, 360, h - 10, z=z - 1)
        for r, a in ((60, 0.10), (110, 0.05)):
            ax.add_patch(Circle((x - 30, taban + h - 6), r, fc=AMBER2, alpha=a, zorder=z))


def sis(ax, y0, y1, renk=GRI, alpha=0.25, z=8):
    for i in range(12):
        ax.add_patch(Rectangle((0, y0 + (y1 - y0) * i / 12), 1920, (y1 - y0) / 12, fc=renk,
                               alpha=alpha * (1 - abs(i - 6) / 6), ec="none", zorder=z))


def para(ax, x, y, aci, s=1.0, z=5, alpha=1.0):
    w, h = 150 * s, 70 * s
    t = matplotlib.transforms.Affine2D().rotate_deg_around(x, y, aci) + ax.transData
    r = Rectangle((x - w / 2, y - h / 2), w, h, fc="#7FA37A", ec="#4E6B4A", lw=2, zorder=z, alpha=alpha)
    r.set_transform(t)
    ax.add_patch(r)
    c = Ellipse((x, y), 30 * s, 40 * s, fc="#4E6B4A", zorder=z + 0.1, alpha=alpha)
    c.set_transform(t)
    ax.add_patch(c)


def bina_cephe(ax, x, taban, w, h, renk, pencere=LACIVERT, isikli=(), z=2, kapi=True, tohum=1):
    kutu(ax, x, taban, w, h, renk, z)
    rnd = random.Random(tohum)
    sutun = max(2, int(w // 110))
    for kat in range(1, int(h // 150)):
        for c in range(sutun):
            px = x + 30 + c * (w - 60) / sutun
            py = taban + kat * 150
            ren = AMBER2 if (kat, c) in isikli or rnd.random() < 0.0 else pencere
            kutu(ax, px, py, 60, 85, ren, z + 0.5)
    if kapi:
        kutu(ax, x + w / 2 - 40, taban, 80, 140, GECE, z + 0.5)


# --- Trendyol sahneleri -----------------------------------------------------

def telefon(ax, x, y, w=360, h=700, z=6, ekran="#E9E2D2"):
    kutu(ax, x - w / 2, y, w, h, GECE, z, r=w * 0.12)
    kutu(ax, x - w / 2 + 18, y + 45, w - 36, h - 90, ekran, z + 0.5, r=w * 0.05)


def paket(ax, x, y, s=1.0, z=5, renk="#C9945A", aci=0):
    t = matplotlib.transforms.Affine2D().rotate_deg_around(x, y, aci) + ax.transData
    b = Rectangle((x - 50 * s, y - 40 * s), 100 * s, 80 * s, fc=renk, ec="#8E6A3C", lw=2, zorder=z)
    b.set_transform(t)
    ax.add_patch(b)
    bant = Rectangle((x - 9 * s, y - 40 * s), 18 * s, 80 * s, fc=AMBER2, zorder=z + 0.1, alpha=0.9)
    bant.set_transform(t)
    ax.add_patch(bant)


def askili(ax, x, y, renk, s=1.0, z=4):
    ax.plot([x, x], [y, y + 30 * s], color=GRI, lw=3, zorder=z)
    poly(ax, [(x - 70 * s, y), (x + 70 * s, y), (x + 55 * s, y - 160 * s), (x - 55 * s, y - 160 * s)], renk, z)
    poly(ax, [(x - 70 * s, y), (x - 110 * s, y - 70 * s), (x - 85 * s, y - 85 * s), (x - 55 * s, y - 40 * s)], renk, z)
    poly(ax, [(x + 70 * s, y), (x + 110 * s, y - 70 * s), (x + 85 * s, y - 85 * s), (x + 55 * s, y - 40 * s)], renk, z)


def t02():
    fig, ax = tuval("#24365A", GECE)
    for r, a in ((420, 0.08), (260, 0.12)):
        ax.add_patch(Circle((1350, 820), r, fc=AMBER2, alpha=a, zorder=1))
    ax.plot([1350, 1350], [1080, 900], color=GRI, lw=4, zorder=2)
    poly(ax, [(1270, 900), (1430, 900), (1390, 830), (1310, 830)], AMBER, 2.5)
    kutu(ax, 250, 250, 1420, 40, "#6E5138", 3)
    kutu(ax, 330, 0, 40, 250, "#4A3523", 3)
    kutu(ax, 1550, 0, 40, 250, "#4A3523", 3)
    poly(ax, [(760, 290), (1160, 290), (1210, 320), (710, 320)], "#3A4A66", 4)
    poly(ax, [(790, 320), (1130, 320), (1100, 560), (820, 560)], GECE, 4)
    kutu(ax, 835, 345, 250, 190, MAVI, 4.2, alpha=0.6)
    for i, (x, s, r) in enumerate(((480, 1.0, "#C9945A"), (560, 0.7, "#DDAE72"), (1350, 0.9, "#C9945A"))):
        paket(ax, x, 290 + 40 * s, s, z=5 + i * 0.1, renk=r)
    paket(ax, 520, 400, 0.6, z=5.5, renk="#DDAE72", aci=8)
    ax.plot([1300, 1300], [290, 470], color=GRI, lw=3, zorder=5)
    askili(ax, 1300, 470, TURUNCU, 0.8, z=5)
    ax.add_patch(Ellipse((1200, 305), 90, 22, fc=KREM, zorder=5))
    kutu(ax, 1185, 305, 30, 40, KREM, 5)
    return fig, ax


def t04():
    fig, ax = tuval("#2B3F60", LACIVERT)
    kutu(ax, 200, 800, 1000, 18, GRI, 3)
    for x in (220, 1160):
        kutu(ax, x, 80, 18, 738, GRI, 3)
    renkler = [AMBER, TURUNCU, MAVI, KREM, "#7FA37A", AMBER2]
    for i, x in enumerate(range(330, 1120, 150)):
        askili(ax, x, 790, renkler[i % len(renkler)], 0.95, z=4 + i * 0.01)
    poly(ax, [(980, 640), (1120, 640), (1150, 560), (1010, 560)], TURUNCU, 6)
    ax.text(1065, 600, "%", ha="center", va="center", fontsize=60, weight="bold", color=KREM, zorder=7)
    ax.add_patch(Circle((1530, 600), 230, fc=KREM, zorder=6))
    ax.add_patch(Circle((1530, 600), 200, fc=GECE, zorder=6.1))
    ax.add_patch(Wedge((1530, 600), 200, 90 - 290, 90, fc=AMBER, alpha=0.85, zorder=6.2))
    ax.add_patch(Circle((1530, 600), 150, fc=GECE, zorder=6.3))
    kutu(ax, 1505, 830, 50, 50, KREM, 6)
    ax.plot([1530, 1530], [600, 710], color=KREM, lw=10, zorder=6.4, solid_capstyle="round")
    ax.plot([1530, 1610], [600, 560], color=AMBER, lw=8, zorder=6.4, solid_capstyle="round")
    return fig, ax


def t07():
    fig, ax = tuval("#2B3F60", "#15223A")
    telefon(ax, 1480, 190, 380, 740)
    for k in range(3):
        y = 760 - k * 190
        kutu(ax, 1325, y, 310, 150, KREM if k else AMBER2, 7, r=14)
        kutu(ax, 1340, y + 15, 120, 120, [TURUNCU, MAVI, "#7FA37A"][k], 7.2, r=10)
        kutu(ax, 1480, y + 95, 130, 14, GRI, 7.2, r=7)
        kutu(ax, 1480, y + 60, 90, 14, GRI, 7.2, r=7)
    renk = [AMBER, TURUNCU, MAVI, "#7FA37A", KREM]
    for i in range(5):
        x, y = 110, 120 + i * 190
        kutu(ax, x, y, 260, 140, LACIVERT3, 3, r=10)
        for j in range(5):
            poly(ax, [(x + j * 52, y + 140), (x + (j + 1) * 52, y + 140), (x + (j + 1) * 52, y + 175), (x + j * 52, y + 175)],
                 renk[i] if j % 2 else KREM, 3.2)
        kutu(ax, x + 95, y, 70, 90, GECE, 3.1)
        xs = np.linspace(x + 270, 1270, 60)
        ys = y + 70 + (520 - (y + 70)) * ((xs - xs[0]) / (xs[-1] - xs[0])) ** 2
        ax.plot(xs, ys, color=AMBER2, lw=3, alpha=0.6, zorder=2.5)
        for t in (0.3, 0.6, 0.85):
            k = int(t * 59)
            paket(ax, xs[k], ys[k], 0.35, z=4, renk=renk[i])
    return fig, ax


def t08():
    fig, ax = tuval(GECE, "#132036")
    kutu(ax, 120, 640, 420, 260, LACIVERT3, 2, r=10)
    poly(ax, [(100, 900), (560, 900), (330, 990)], LACIVERT2, 2)
    kutu(ax, 270, 640, 120, 140, AMBER2, 2.5)
    yollar = [((330, 640), (900, 420), (1700, 300)), ((330, 640), (1000, 700), (1750, 760)),
              ((330, 640), (700, 200), (1300, 120))]
    for (a, b, c) in yollar:
        t = np.linspace(0, 1, 80)
        xs = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * b[0] + t ** 2 * c[0]
        ys = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * b[1] + t ** 2 * c[1]
        ax.plot(xs, ys, color=LACIVERT3, lw=26, zorder=1.5, solid_capstyle="round")
        ax.plot(xs, ys, color=AMBER, lw=3, ls=(0, (12, 12)), zorder=1.6)
        ev_x, ev_y = c
        poly(ax, [(ev_x - 60, ev_y), (ev_x + 60, ev_y), (ev_x + 60, ev_y + 80), (ev_x, ev_y + 130), (ev_x - 60, ev_y + 80)],
             LACIVERT2, 2)
        kutu(ax, ev_x - 18, ev_y + 30, 36, 40, AMBER2, 2.2)
        k = 45
        x0, y0 = xs[k], ys[k]
        kutu(ax, x0 - 80, y0 - 10, 120, 70, KREM, 4, r=8)
        kutu(ax, x0 + 40, y0 - 10, 50, 50, MAVI, 4, r=6)
        for wx in (x0 - 50, x0 + 55):
            ax.add_patch(Circle((wx, y0 - 12), 14, fc=GECE, zorder=4.2))
    return fig, ax


def t09():
    fig, ax = tuval("#2B3F60", LACIVERT)
    telefon(ax, 420, 220, 320, 640, ekran="#DCE6F2")
    telefon(ax, 1500, 220, 320, 640, ekran="#F2E6D2")
    for x in (420, 1500):
        kutu(ax, x - 110, 560, 220, 220, LACIVERT3, 7, r=12)
        kutu(ax, x - 110, 470, 220, 40, AMBER if x < 960 else MAVI, 7, r=20)
    t = np.linspace(0, 1, 60)
    ax.plot(600 + 720 * t, 760 + 160 * np.sin(np.pi * t), color=AMBER2, lw=4, ls=(0, (10, 10)), zorder=3)
    ax.plot(1320 - 720 * t, 420 - 140 * np.sin(np.pi * t), color=GRI, lw=4, ls=(0, (10, 10)), zorder=3)
    askili(ax, 960, 860, TURUNCU, 1.2, z=8)
    ax.add_patch(Circle((960, 300), 46, fc=AMBER, zorder=8))
    ax.text(960, 300, "↺", ha="center", va="center", fontsize=54, color=GECE, zorder=9)
    return fig, ax


def t11():
    fig, ax = tuval("#5A6E96", "#F2A541")
    ax.add_patch(Circle((960, 330), 140, fc=AMBER2, zorder=1))
    kutu(ax, 0, 0, 1920, 230, "#1E2D47", 1.5)
    silüet_sehir(ax, 230, LACIVERT2, 2, kubbeli=True, tohum=41, yukseklik=0.9)
    rnd = random.Random(11)
    x = 1500
    while x < 1920:
        w = rnd.randint(60, 120)
        kutu(ax, x, 230, w, rnd.randint(200, 420), "#22324E", 2.2)
        x += w + 5
    kutu(ax, 0, 300, 1920, 30, GECE, 3)
    for px in range(60, 1920, 220):
        poly(ax, [(px, 330), (px + 30, 330), (px + 15, 520)], GECE, 3)
        ax.plot([px + 15, px + 15 - 110], [520, 330], color=GECE, lw=3, zorder=3)
        ax.plot([px + 15, px + 15 + 110], [520, 330], color=GECE, lw=3, zorder=3)
    for i, px in enumerate(range(150, 1800, 260)):
        paket(ax, px, 365, 0.4, z=4, renk="#DDAE72" if i % 2 else "#C9945A")
    return fig, ax


def t15():
    fig, ax = tuval("#2C3E66", "#E08A4A")
    silüet_sehir(ax, 0, GECE, 3, kubbeli=False, tohum=15, yukseklik=1.8)
    for r, a in ((420, 0.08), (240, 0.12)):
        ax.add_patch(Circle((1080, 760), r, fc=AMBER2, alpha=a, zorder=2))
    hs = [180, 260, 360, 520, 860]
    for i, h in enumerate(hs):
        renk = AMBER if i == 4 else LACIVERT3
        kutu(ax, 640 + i * 120, 120, 90, h, renk, 4, r=8)
    ax.annotate("", xy=(1300, 1040), xytext=(1150, 840),
                arrowprops=dict(arrowstyle="-|>", color=KREM, lw=8, mutation_scale=60), zorder=5)
    return fig, ax


def t16():
    fig, ax = tuval("#5A4430", "#2E2218")
    for x in range(0, 1920, 160):
        kutu(ax, x + 6, 300, 148, 780, "#6B4F35", 1)
    kutu(ax, 930, 120, 60, 640, "#B98A3A", 3)
    kutu(ax, 760, 100, 400, 40, "#8E6A2C", 3)
    kutu(ax, 520, 740, 880, 24, "#B98A3A", 3)
    ax.add_patch(Circle((960, 780), 30, fc=AMBER, zorder=3.5))
    for x, y in ((560, 520), (1360, 600)):
        ax.plot([x, x - 120], [752, y], color="#8E6A2C", lw=3, zorder=3)
        ax.plot([x, x + 120], [752, y], color="#8E6A2C", lw=3, zorder=3)
        ax.add_patch(Wedge((x, y), 150, 180, 360, fc="#B98A3A", zorder=3.2))
    poly(ax, [(500, 520), (620, 520), (610, 640), (510, 640)], TURUNCU, 4)
    ax.plot([525, 535, 595, 605], [640, 670, 670, 640], color=GECE, lw=6, zorder=4)
    for i in range(5):
        w = [180, 120, 200, 140, 90][i]
        kutu(ax, 1270, 610 + i * 28, w, 14, ["#8CB6D9", AMBER2, "#8CB6D9", KREM, AMBER2][i], 4, r=6)
    return fig, ax


def t18():
    fig, ax = tuval("#2B3F60", "#15223A")
    telefon(ax, 960, 60, 640, 980)
    kutu(ax, 680, 860, 560, 60, KREM, 7, r=30)
    kutu(ax, 700, 880, 30, 20, GRI, 7.2, r=10)
    for k in range(4):
        y = 660 - k * 190
        parlak = k == 0
        kutu(ax, 680, y, 560, 170, AMBER2 if parlak else "#D8D0C0", 7, r=16,
             ec=AMBER if parlak else "none", lw=6 if parlak else 0)
        kutu(ax, 700, y + 20, 130, 130, [TURUNCU, MAVI, "#7FA37A", GRI][k], 7.2, r=10)
        kutu(ax, 860, y + 105, 240, 16, GECE if parlak else GRI, 7.2, r=8)
        kutu(ax, 860, y + 65, 160, 16, GECE if parlak else GRI, 7.2, r=8)
        if parlak:
            for r, a in ((380, 0.10), (240, 0.12)):
                ax.add_patch(Ellipse((960, y + 85), r * 3, r, fc=AMBER2, alpha=a, zorder=6.8))
    for k in range(1, 4):
        ax.annotate("", xy=(1320, 640 - k * 190), xytext=(1320, 720 - k * 190),
                    arrowprops=dict(arrowstyle="-|>", color=TURUNCU, lw=5, mutation_scale=34), zorder=8)
    return fig, ax


def t20():
    fig, ax = tuval("#4A5E8C", "#F2A541")
    ax.add_patch(Circle((420, 380), 150, fc=AMBER2, zorder=1))
    for y0, renk in ((0, "#C9945A"), (80, "#D9A86A")):
        t = np.linspace(0, 1920, 200)
        ax.fill_between(t, y0, y0 + 120 + 50 * np.sin(t / 260 + y0), color=renk, zorder=2 + y0 / 1000)
    rnd = random.Random(20)
    x = 700
    while x < 1880:
        w = rnd.randint(50, 110)
        h = rnd.randint(200, 620)
        kutu(ax, x, 190, w, h, "#2A3554", 2.5)
        x += w + rnd.randint(6, 20)
    poly(ax, [(1300, 190), (1340, 190), (1325, 950)], "#2A3554", 2.6)
    for i in range(6):
        paket(ax, 300 + i * 230, 700 + 120 * math.sin(i), 0.55, z=4, aci=rnd.uniform(-20, 20))
        ax.plot([300 + i * 230 - 120, 300 + i * 230 - 50], [700 + 120 * math.sin(i)] * 2, color=KREM,
                lw=4, alpha=0.4, zorder=3.9)
    return fig, ax


def t23():
    fig, ax = tuval(GECE, LACIVERT)
    kutu(ax, 0, 0, 1920, 200, "#14203A", 1)
    bina_cephe(ax, 0, 200, 600, 880, LACIVERT2, isikli={(2, 1), (3, 3)}, tohum=7)
    bina_cephe(ax, 1360, 200, 560, 880, LACIVERT2, isikli={(1, 2)}, tohum=8)
    kutu(ax, 660, 200, 640, 380, LACIVERT3, 1.5)
    kutu(ax, 700, 200, 560, 260, "#F0C47A", 1.6, alpha=0.85)
    kutu(ax, 680, 480, 600, 70, TURUNCU, 1.7)
    poly(ax, [(700, 200), (1260, 200), (1400, 0), (560, 0)], AMBER2, 1.2, alpha=0.2)
    motor(ax, 900, 110, s=1.2, kask=KREM, kutu_renk=TURUNCU, z=6)
    sokak_lambasi(ax, 1500, 200, 560)
    return fig, ax


def t25():
    fig, ax = tuval("#3B4D78", "#F2A541")
    for lon in range(-180, 181, 30):
        pass
    rng = np.random.default_rng(25)
    for _ in range(520):
        x, y = rng.uniform(150, 1770), rng.uniform(520, 1020)
        if ((x - 700) / 420) ** 2 + ((y - 780) / 220) ** 2 < 1 or ((x - 1320) / 360) ** 2 + ((y - 820) / 200) ** 2 < 1:
            ax.add_patch(Circle((x, y), 6, fc=KREM, alpha=0.35, zorder=1.5))
    kutu(ax, 0, 0, 1920, 260, "#6E5138", 2)
    poly(ax, [(760, 260), (1160, 260), (1120, 300), (800, 300)], GECE, 3)
    poly(ax, [(800, 290), (1120, 290), (1060, 330), (860, 330)], "#3A4A66", 3.1)
    for i, (x, y, s) in enumerate(((900, 420, 0.6), (1020, 520, 0.7), (760, 600, 0.75),
                                   (1180, 680, 0.8), (600, 800, 0.85), (1400, 860, 0.9))):
        ax.plot([960, x], [330, y], color=AMBER2, lw=3, alpha=0.35, zorder=3.5)
        paket(ax, x, y, s, z=4 + i * 0.1, aci=(i - 3) * 6)
    return fig, ax


def kucuk_resim():
    fig, ax = tuval("#1B2A41", "#0B1320")
    for r, a in ((560, 0.10), (340, 0.14)):
        ax.add_patch(Circle((1380, 520), r, fc=AMBER2, alpha=a, zorder=0.7))
    telefon(ax, 1380, 80, 420, 820)
    for k in range(3):
        y = 680 - k * 200
        kutu(ax, 1205, y, 350, 160, KREM if k else AMBER2, 7, r=14)
        kutu(ax, 1220, y + 15, 130, 130, [TURUNCU, MAVI, "#7FA37A"][k], 7.2, r=10)
    for i, (x, y, s) in enumerate(((240, 200, 0.9), (420, 360, 0.7), (180, 480, 0.6), (620, 180, 0.75))):
        paket(ax, x, y, s, z=5, aci=(i - 2) * 9)
    kutu(ax, 0, 0, 1920, 70, "#0B1320", 3)
    return fig, ax


CIZIMLER = {2: t02, 4: t04, 7: t07, 8: t08, 9: t09, 11: t11, 15: t15, 16: t16, 18: t18, 20: t20,
            23: t23, 25: t25, "kucuk_resim": kucuk_resim}


def main():
    secili = [int(a) if a.isdigit() else a for a in sys.argv[1:]] or list(CIZIMLER)
    print("İllüstrasyonlar çiziliyor:")
    for no in secili:
        fig, ax = CIZIMLER[no]()
        kaydet(fig, ax, no)


if __name__ == "__main__":
    main()
