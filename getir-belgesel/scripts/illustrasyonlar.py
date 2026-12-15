"""Yapay zeka görseli olmayan 16 sahne için özgün, düz vektör illüstrasyonlar çizer.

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


# --- Sahneler ---------------------------------------------------------------

def s03():
    fig, ax = tuval(GECE, LACIVERT)
    poly(ax, [(0, 0), (1920, 0), (1060, 470), (860, 470)], "#162236", 1)
    for i in range(7):
        y0 = 40 + i * 70
        k = 1 - i / 7.5
        poly(ax, [(955 - 6 * k, y0), (965 + 6 * k, y0), (963, y0 + 35 * k), (957, y0 + 35 * k)], AMBER, 1.5, alpha=0.6)
    for i, x in enumerate((260, 1660)):
        bina_cephe(ax, -60 if i == 0 else 1560, 380, 420, 700, LACIVERT2, tohum=i, kapi=False)
    for x, h in ((640, 330), (1290, 330)):
        sokak_lambasi(ax, x, 440, h)
    motor(ax, 960, 120, s=1.25, arkadan=True)
    ax.add_patch(Ellipse((960, 105), 260, 40, fc=GECE, alpha=0.6, zorder=5))
    sis(ax, 380, 760, alpha=0.18)
    return fig, ax


def s05():
    fig, ax = tuval("#2A3E5E", "#F2A541")
    silüet_sehir(ax, 0, LACIVERT2, 2, tohum=5, yukseklik=1.6)
    kutu(ax, 760, 80, 400, 820, GECE, 6, r=50)
    kutu(ax, 780, 130, 360, 720, "#E9E2D2", 7, r=18)
    for gx in range(800, 1140, 60):
        ax.plot([gx, gx], [140, 840], color="#D2C8B4", lw=2, zorder=7.5)
    for gy in range(160, 840, 60):
        ax.plot([790, 1130], [gy, gy], color="#D2C8B4", lw=2, zorder=7.5)
    ax.plot([820, 900, 900, 1060, 1060], [200, 200, 460, 460, 760], color=MAVI, lw=10, zorder=8,
            solid_capstyle="round")
    for (cx, cy) in ((900, 330), (1000, 560), (840, 640), (1090, 300)):
        kutu(ax, cx - 22, cy - 14, 44, 28, AMBER, 9, r=6)
    ax.add_patch(Circle((1060, 760), 22, fc=TURUNCU, zorder=9))
    kutu(ax, 900, 860, 120, 12, "#3A4A66", 8, r=6)
    return fig, ax


def s06():
    fig, ax = tuval("#26395A", LACIVERT)
    kutu(ax, 360, 120, 1200, 420, AMBER, 3, r=40)
    kutu(ax, 420, 540, 1080, 40, "#C9862F", 3, r=10)
    poly(ax, [(420, 560), (1500, 560), (1430, 940), (490, 940)], "#C9862F", 2)
    kutu(ax, 470, 160, 980, 360, GECE, 3.5, r=20)
    for x in (380, 1460):
        kutu(ax, x, 170, 80, 120, TURUNCU, 4, r=12)
    kutu(ax, 840, 250, 280, 260, "#D9C29A", 5, r=10)
    kutu(ax, 860, 500, 240, 30, "#C4AA7D", 5)
    for i, x in enumerate((700, 1150, 1240)):
        kutu(ax, x, 210, 60, 160, "#8CB6D9", 5, r=14, alpha=0.9)
        kutu(ax, x + 18, 370, 24, 26, KREM, 5)
    ax.add_patch(Ellipse((930, 540), 260, 90, angle=12, fc="#D99A4E", zorder=6))
    for dx in (-70, -10, 50):
        ax.plot([930 + dx, 945 + dx], [500, 580], color="#B27532", lw=5, zorder=6.5)
    for r, a in ((380, 0.10), (240, 0.12), (130, 0.18)):
        ax.add_patch(Circle((960, 720), r, fc=AMBER2, alpha=a, zorder=1.5))
    ax.add_patch(Circle((960, 760), 34, fc=AMBER2, zorder=7))
    kutu(ax, 944, 700, 32, 40, KREM, 7, r=6)
    for ang in range(0, 360, 45):
        r0, r1 = 55, 85
        ax.plot([960 + r0 * math.cos(math.radians(ang)), 960 + r1 * math.cos(math.radians(ang))],
                [760 + r0 * math.sin(math.radians(ang)), 760 + r1 * math.sin(math.radians(ang))],
                color=AMBER2, lw=6, zorder=7, solid_capstyle="round")
    return fig, ax


def s08():
    fig, ax = tuval("#2A3E5E", LACIVERT)
    kutu(ax, 0, 0, 1920, 200, "#16233A", 1)
    for x in range(40, 1920, 160):
        kutu(ax, x, 95, 80, 10, GRI, 1.2, alpha=0.5)
    alfa = 0.45
    kutu(ax, 120, 200, 520, 260, LACIVERT3, 3, r=20, alpha=alfa)
    poly(ax, [(640, 200), (800, 200), (800, 360), (720, 440), (640, 440)], LACIVERT3, 3, alpha=alfa)
    kutu(ax, 690, 330, 70, 80, "#8CB6D9", 3.5, alpha=alfa)
    for wx in (250, 680):
        ax.add_patch(Circle((wx, 200), 50, fc=GECE, zorder=4, alpha=0.6))
    ax.annotate("", xy=(1080, 330), xytext=(880, 330),
                arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=8, mutation_scale=60), zorder=6)
    for i, (x, y, s) in enumerate(((1250, 190, 0.9), (1560, 230, 0.75), (1380, 420, 0.6), (1720, 400, 0.55))):
        motor(ax, x, y, s=s, z=6 + i)
    for (x, y) in ((1180, 470), (1820, 600)):
        for wx in (-45, 45):
            ax.add_patch(Circle((x + wx, y), 30, fill=False, ec=KREM, lw=5, zorder=7))
        ax.plot([x - 45, x, x + 45, x - 10, x - 45], [y, y + 60, y, y, y], color=KREM, lw=5, zorder=7)
    return fig, ax


def s10():
    fig, ax = tuval(GECE, LACIVERT)
    kutu(ax, 0, 0, 1920, 140, "#14203A", 1)
    bina_cephe(ax, 0, 140, 520, 940, LACIVERT2, isikli={(2, 1), (4, 0)}, tohum=2)
    bina_cephe(ax, 1420, 140, 500, 940, LACIVERT2, isikli={(3, 2)}, tohum=3)
    kutu(ax, 560, 140, 820, 700, LACIVERT3, 2)
    kutu(ax, 640, 140, 660, 460, "#F0C47A", 2.5)
    for sy in (220, 330, 440):
        kutu(ax, 660, sy, 620, 12, "#B5853F", 3)
        rnd = random.Random(sy)
        x = 670
        while x < 1260:
            w = rnd.randint(30, 60)
            kutu(ax, x, sy + 12, w, rnd.randint(40, 90), rnd.choice([AMBER, TURUNCU, MAVI, KREM, "#7FA37A"]), 3.2)
            x += w + 8
    for i in range(16):
        kutu(ax, 640, 600 - i * 9 - 0, 660, 7, GRI if i % 2 else "#7A879B", 4)
    kutu(ax, 640, 455, 660, 145, "#6C7A90", 3.9)
    for i in range(10):
        kutu(ax, 640, 455 + i * 14.5, 660, 4, "#5A677C", 4)
    poly(ax, [(640, 140), (1300, 140), (1500, 0), (440, 0)], AMBER2, 1.5, alpha=0.25)
    kutu(ax, 600, 800, 740, 40, GECE, 3)
    return fig, ax


def s11():
    fig, ax = tuval("#2B3F60", LACIVERT)
    kutu(ax, 200, 80, 1520, 920, "#2F4366", 1, r=30)
    ax.add_patch(Ellipse((960, 420), 620, 220, fc="#D9C29A", zorder=3))
    poly(ax, [(660, 420), (1260, 420), (1200, 120), (720, 120)], "#D9C29A", 2.8)
    ax.add_patch(Ellipse((960, 420), 540, 170, fc="#A68A5B", zorder=3.1))
    oge = [((720, 760), (90, 130), "#8CB6D9", -20), ((1180, 800), (140, 90), "#D99A4E", 25),
           ((860, 640), (110, 110), TURUNCU, 10), ((1060, 620), (80, 140), "#7FA37A", -10),
           ((960, 860), (120, 80), AMBER, 0)]
    for (x, y), (w, h), r, aci in oge:
        b = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=14",
                           fc=r, ec="none", zorder=5)
        b.set_transform(matplotlib.transforms.Affine2D().rotate_deg_around(x, y, aci) + ax.transData)
        ax.add_patch(b)
        for k in range(1, 4):
            ax.plot([x - k * 30, x - k * 30 - 40], [y + 30, y + 30 + 60], color=KREM, lw=4,
                    alpha=0.25 * (4 - k) / 3, zorder=4)
    for (x, y, aci) in ((520, 300, 30), (1400, 300, -30)):
        e = Ellipse((x, y), 260, 120, fc="#C99272", zorder=4)
        e.set_transform(matplotlib.transforms.Affine2D().rotate_deg_around(x, y, aci) + ax.transData)
        ax.add_patch(e)
        kutu(ax, x - 200 if x < 960 else x + 60, y - 160, 140, 120, LACIVERT3, 3.9, r=30)
    ax.add_patch(Circle((1560, 820), 120, fc=KREM, zorder=6))
    ax.add_patch(Circle((1560, 820), 100, fc=GECE, zorder=6.1))
    kutu(ax, 1545, 935, 30, 40, KREM, 6)
    ax.plot([1560, 1560], [820, 900], color=AMBER, lw=8, zorder=6.2, solid_capstyle="round")
    ax.plot([1560, 1625], [820, 790], color=KREM, lw=6, zorder=6.2, solid_capstyle="round")
    ax.add_patch(Wedge((1560, 820), 100, 90, 90 + 72, fc=AMBER, alpha=0.35, zorder=6.15))
    return fig, ax


def s13():
    fig, ax = tuval(GECE, "#132036")
    rnd = random.Random(13)
    for i in range(-10, 30):
        ax.plot([i * 90, i * 90 + 600], [0, 1080], color=LACIVERT2, lw=rnd.choice([2, 2, 6]), zorder=1)
    for i in range(0, 14):
        ax.plot([0, 1920], [i * 85 + rnd.randint(-20, 20), i * 85 + 300], color=LACIVERT2,
                lw=rnd.choice([2, 2, 5]), zorder=1)
    cx, cy = 980, 540
    ax.add_patch(Circle((cx, cy), 330, fill=False, ec=AMBER, lw=4, ls="--", zorder=3))
    ax.add_patch(Circle((cx, cy), 330, fc=AMBER, alpha=0.06, zorder=2))
    rng = np.random.default_rng(3)
    pts = rng.normal(0, 140, (420, 2))
    for (dx, dy) in pts:
        d = math.hypot(dx, dy)
        if d > 330:
            continue
        ax.add_patch(Circle((cx + dx, cy + dy), 6, fc=AMBER2, alpha=0.85, zorder=4))
        ax.add_patch(Circle((cx + dx, cy + dy), 14, fc=AMBER2, alpha=0.12, zorder=3.5))
    for _ in range(60):
        x, y = rnd.uniform(0, 1920), rnd.uniform(0, 1080)
        if math.hypot(x - cx, y - cy) > 380:
            ax.add_patch(Circle((x, y), 5, fc=GRI, alpha=0.5, zorder=4))
    kutu(ax, cx - 32, cy - 32, 64, 64, TURUNCU, 6, r=10)
    poly(ax, [(cx - 40, cy + 30), (cx + 40, cy + 30), (cx, cy + 62)], TURUNCU, 6)
    return fig, ax


def s14():
    fig, ax = tuval("#3A4F73", "#1E2D47")
    kutu(ax, 0, 0, 1920, 170, "#1A2740", 1)
    kutu(ax, 0, 170, 1920, 30, "#2A3A58", 1)
    renkler = [LACIVERT2, "#33476B", "#2A3D5E", "#3A4F75"]
    x = 0
    for i, w in enumerate((420, 380, 460, 360, 420)):
        bina_cephe(ax, x, 200, w, 880, renkler[i % 4], pencere="#22324E", tohum=i, kapi=False)
        kutu(ax, x + w / 2 - 50, 200, 100, 170, GECE, 3)
        if i in (0, 2, 3):
            ax.add_patch(Ellipse((x + w / 2 + 80, 230), 70, 30, fc=GECE, alpha=0.4, zorder=3.5))
            poly(ax, [(x + w / 2 + 55, 215), (x + w / 2 + 105, 215), (x + w / 2 + 112, 290),
                      (x + w / 2 + 48, 290)], "#D9C29A", 4)
            ax.add_patch(Ellipse((x + w / 2 + 80, 292), 64, 18, fc="#C4AA7D", zorder=4.1))
            kutu(ax, x + w / 2 + 62, 290, 12, 30, "#8CB6D9", 4.2)
        x += w
    for i in range(30):
        ax.add_patch(Circle((random.Random(i).uniform(0, 1920), random.Random(i + 99).uniform(150, 1080)),
                            2, fc=KREM, alpha=0.15, zorder=5))
    return fig, ax


def s15():
    fig, ax = tuval("#1E2D47", "#E08A4A")
    ax.add_patch(Circle((1450, 300), 160, fc=AMBER2, alpha=0.9, zorder=1))
    silüet_sehir(ax, 0, GECE, 3, tohum=15, yukseklik=1.4)
    rnd = random.Random(150)
    for i in range(40):
        x, y = rnd.uniform(40, 1880), rnd.uniform(380, 1060)
        s = rnd.uniform(0.5, 1.1)
        para(ax, x, y, rnd.uniform(-60, 60), s, z=4 + s, alpha=0.55 + 0.4 * s / 1.1)
    return fig, ax


def s17():
    fig, ax = tuval("#26395A", GECE)
    for r, a in ((520, 0.06), (360, 0.08), (220, 0.12)):
        ax.add_patch(Circle((960, 760), r, fc=AMBER2, alpha=a, zorder=1))
    ax.add_patch(Ellipse((960, 160), 900, 90, fc="#0B1422", zorder=1.5))
    for (cx, n) in ((760, 7), (960, 11), (1160, 5)):
        for i in range(n):
            y = 170 + i * 28
            ax.add_patch(Ellipse((cx, y), 170, 44, fc="#B98A3A", ec="#8E6A2C", lw=2, zorder=2 + i * 0.01))
            kutu(ax, cx - 85, y - 14, 170, 14, "#A07830", 2 + i * 0.01)
        ax.add_patch(Ellipse((cx, 170 + n * 28), 170, 44, fc=AMBER, ec="#8E6A2C", lw=2, zorder=3))
    # Origami tek boynuzlu at: geometrik kağıt katları (özgün çizim)
    tx, ty = 960, 170 + 11 * 28 + 10
    kat = [
        ([(tx - 120, ty), (tx - 90, ty + 140), (tx - 60, ty)], "#E9E2D2"),
        ([(tx + 40, ty), (tx + 70, ty + 140), (tx + 100, ty)], "#D9D0BE"),
        ([(tx - 110, ty + 130), (tx + 90, ty + 130), (tx + 60, ty + 230), (tx - 90, ty + 220)], "#F4EDE1"),
        ([(tx - 110, ty + 130), (tx - 90, ty + 220), (tx - 170, ty + 180)], "#D2C8B4"),
        ([(tx + 60, ty + 230), (tx + 90, ty + 130), (tx + 140, ty + 330), (tx + 110, ty + 350)], "#E9E2D2"),
        ([(tx + 110, ty + 350), (tx + 140, ty + 330), (tx + 230, ty + 330), (tx + 200, ty + 370)], "#F4EDE1"),
        ([(tx + 140, ty + 330), (tx + 230, ty + 330), (tx + 150, ty + 300)], "#D2C8B4"),
        ([(tx + 150, ty + 365), (tx + 175, ty + 365), (tx + 190, ty + 470)], AMBER2),
        ([(tx + 105, ty + 330), (tx + 125, ty + 290), (tx + 132, ty + 340)], "#D2C8B4"),
    ]
    for pts, r in kat:
        poly(ax, pts, r, 5)
        ax.add_patch(Polygon(pts, closed=True, fill=False, ec="#B9AE98", lw=1.5, zorder=5.1))
    return fig, ax


def s19():
    fig, ax = tuval("#2C4363", "#16243B")
    bina_cephe(ax, -40, 300, 560, 780, "#23365A", pencere="#1A2944", isikli={(2, 1), (3, 3)}, tohum=4)
    bina_cephe(ax, 1420, 300, 540, 780, "#23365A", pencere="#1A2944", isikli={(1, 0)}, tohum=5)
    for x in (120, 1500):
        kutu(ax, x, 300, 300, 170, "#F0C47A", 2.5, alpha=0.8)
        kutu(ax, x - 20, 470, 340, 30, "#3B5276", 3)
    poly(ax, [(0, 0), (1920, 0), (1420, 300), (520, 300)], "#1C2A42", 1.5)
    rnd = random.Random(19)
    for row in range(14):
        y = 10 + row * 21
        for col in range(-2, 30):
            x = col * 75 + (row % 2) * 37 + 520 * (row / 14) - 260 * (row / 14)
            ax.add_patch(Ellipse((x, y), 60 * (1 - row / 22), 14, fc="#2A3B58", alpha=0.8, zorder=1.6))
    for i in range(6):
        ax.add_patch(Ellipse((rnd.uniform(300, 1600), rnd.uniform(20, 250)), 200, 18, fc=AMBER2,
                             alpha=0.18, zorder=1.7))
    motor(ax, 880, 150, s=1.3, kask=MAVI, kutu_renk=AMBER, z=6)
    for i in range(380):
        x, y = rnd.uniform(0, 1920), rnd.uniform(0, 1080)
        ax.plot([x, x - 12], [y, y - 50], color="#B9CDE6", lw=1.5, alpha=0.45, zorder=9)
    return fig, ax


def s20():
    fig, ax = tuval("#2C4363", "#F2A541")
    kutu(ax, 0, 0, 1920, 300, "#1C2A42", 1)
    for x in range(-200, 2200, 260):
        poly(ax, [(x, 140), (x + 160, 140), (x + 150, 160), (x - 10, 160)], KREM, 1.5, alpha=0.5)
    silüet_sehir(ax, 300, LACIVERT2, 1.2, kubbeli=False, tohum=20, yukseklik=1.3)
    motor(ax, 760, 90, s=1.2, kask=KREM, kutu_renk=GRI, z=6)
    motor(ax, 1220, 200, s=1.0, kask=AMBER2, kutu_renk=LACIVERT3, z=5)
    for i, (y, x0) in enumerate(((150, 80), (220, 140), (300, 520), (360, 600), (110, 300))):
        ax.plot([x0, x0 + 380], [y, y], color=KREM, lw=5, alpha=0.35, zorder=4, solid_capstyle="round")
    return fig, ax


def s24():
    fig, ax = tuval(GECE, "#121E31")
    kutu(ax, 0, 0, 1920, 160, "#0C1626", 1)
    kutu(ax, 360, 160, 1200, 760, LACIVERT2, 2)
    kutu(ax, 460, 160, 1000, 560, "#E7B865", 2.3, alpha=0.9)
    kutu(ax, 460, 160, 1000, 90, "#E7B865", 2.3)
    for i in range(34):
        y = 720 - i * 14
        if y < 250:
            break
        kutu(ax, 460, y, 1000, 11, "#6C7A90" if i % 2 else "#7D8BA2", 3)
    kutu(ax, 440, 240, 1040, 16, "#4B5A73", 3.1)
    kutu(ax, 360, 720, 1200, 60, "#24344F", 3)
    poly(ax, [(460, 160), (1460, 160), (1640, 0), (280, 0)], AMBER2, 1.5, alpha=0.22)
    sokak_lambasi(ax, 1700, 160, 620)
    poly(ax, [(820, 250), (1100, 250), (1180, 160), (740, 160)], AMBER2, 2.4, alpha=0.3)
    return fig, ax


def s27():
    fig, ax = tuval("#2B3F60", "#15223A")
    ax.add_patch(Ellipse((960, 170), 1000, 80, fc=GECE, alpha=0.6, zorder=1))
    def yarim(dx, dy, aci, sol):
        t = matplotlib.transforms.Affine2D().rotate_deg_around(960 + dx, 520 + dy, aci) + ax.transData
        x0 = 700 + dx if sol else 960 + dx
        parcalar = [((x0, 300 + dy), 260, 400, "#C9945A"),
                    ((x0, 700 + dy), 260, 90, "#DDAE72")]
        for (px, py), w, h, r in parcalar:
            p = Rectangle((px, py), w, h, fc=r, ec="#8E6A3C", lw=3, zorder=3)
            p.set_transform(t)
            ax.add_patch(p)
        bant = Rectangle((x0 + (200 if sol else 0), 700 + dy), 60, 90, fc=AMBER, zorder=3.2, alpha=0.9)
        bant.set_transform(t)
        ax.add_patch(bant)
        kenar_x = x0 + (260 if sol else 0)
        zig = [(kenar_x, 300 + dy)] + [(kenar_x + (12 if i % 2 else -12) * (1 if sol else -1), 300 + dy + i * 40)
                                        for i in range(1, 12)] + [(kenar_x, 790 + dy)]
        z = Polygon(zig, closed=False, fill=False, ec="#8E6A3C", lw=3, zorder=3.3)
        z.set_transform(t)
        ax.add_patch(z)
    yarim(-90, 30, 6, True)
    yarim(90, -10, -6, False)
    for r, a in ((140, 0.2), (70, 0.35)):
        ax.add_patch(Ellipse((960, 540), r * 0.6, r * 4, fc=AMBER2, alpha=a, zorder=2))
    return fig, ax


def s28():
    fig, ax = tuval("#5A4430", "#2E2218")
    for x in range(0, 1920, 160):
        kutu(ax, x + 6, 420, 148, 640, "#6B4F35", 1)
        kutu(ax, x + 20, 440, 120, 600, "#5E4530", 1.1)
    for x in (300, 1500):
        kutu(ax, x, 520, 120, 420, "#D8E2EE", 1.2, alpha=0.7)
        poly(ax, [(x, 520), (x + 120, 520), (x + 360, 0), (x - 240, 0)], "#E8EEF5", 1.3, alpha=0.08)
    kutu(ax, 560, 380, 800, 260, "#4A3523", 2)
    kutu(ax, 540, 630, 840, 30, "#6E5138", 2.1)
    for x in (760, 920, 1080):
        kutu(ax, x, 640, 90, 200, "#3B2A1C", 2.2, r=20)
    kutu(ax, 0, 0, 1920, 380, "#3A2B1D", 1.5)
    for row, y in enumerate((90, 230)):
        kutu(ax, 120, y, 1680, 30, "#5E4530", 2.5)
        for x in range(180, 1760, 180):
            kutu(ax, x, y + 30, 110, 120, "#4A3523", 2.6, r=12)
    kutu(ax, 900, 690, 120, 120, "#D9C29A", 2.3, r=60, alpha=0.25)
    return fig, ax


def s30():
    fig, ax = tuval("#3B4D78", "#F2A541")
    ax.add_patch(Circle((1500, 330), 130, fc=AMBER2, zorder=1))
    for r, a in ((260, 0.15), (420, 0.08)):
        ax.add_patch(Circle((1500, 330), r, fc=AMBER2, alpha=a, zorder=1))
    kutu(ax, 0, 0, 1920, 260, "#C77D3A", 1.2)
    for i in range(10):
        kutu(ax, 1200 + random.Random(i).uniform(-120, 160), 40 + i * 22, 240 - i * 15, 5, AMBER2, 1.3, alpha=0.5)
    silüet_sehir(ax, 240, "#2A2F4A", 2, tohum=30, yukseklik=1.1)
    kutu(ax, 0, 230, 1920, 20, "#2A2F4A", 2)
    poly(ax, [(0, 0), (0, 380), (280, 420), (620, 330), (900, 160), (1100, 0)], GECE, 4)
    motor(ax, 420, 395, s=0.9, govde="#0B1320", renk="#0B1320", kask="#0B1320", kutu_renk="#0B1320", z=5)
    return fig, ax


def kucuk_resim():
    """Küçük resim arka planı: solda yükselen grafik ve kurye, sağda karanlığa düşen çizgi."""
    fig, ax = tuval("#1B2A41", "#0B1320")
    poly(ax, [(0, 0), (960, 0), (960, 1080), (0, 1080)], AMBER, 0.6, alpha=0.18)
    for r, a in ((520, 0.10), (320, 0.12)):
        ax.add_patch(Circle((700, 560), r, fc=AMBER2, alpha=a, zorder=0.7))
    x = [80, 300, 480, 640, 820, 960, 1120, 1300, 1500, 1760]
    y = [180, 260, 330, 470, 640, 760, 600, 420, 230, 60]
    ax.plot(x[:6], y[:6], color=AMBER, lw=22, solid_capstyle="round", zorder=4)
    ax.plot(x[5:], y[5:], color=TURUNCU, lw=22, solid_capstyle="round", zorder=4)
    for xi, yi in zip(x[:6], y[:6]):
        ax.add_patch(Circle((xi, yi), 22, fc=AMBER2, zorder=5))
    ax.add_patch(Circle((960, 760), 36, fc=KREM, zorder=6))
    poly(ax, [(960, 0), (1920, 0), (1920, 1080), (960, 1080)], GECE, 0.8, alpha=0.55)
    motor(ax, 380, 90, s=0.9, z=7)
    kutu(ax, 0, 0, 1920, 70, "#0B1320", 3)
    return fig, ax


CIZIMLER = {3: s03, 5: s05, 6: s06, 8: s08, 10: s10, 11: s11, 13: s13, 14: s14, 15: s15,
            17: s17, 19: s19, 20: s20, 24: s24, 27: s27, 28: s28, 30: s30,
            "kucuk_resim": kucuk_resim}


def main():
    secili = [int(a) if a.isdigit() else a for a in sys.argv[1:]] or list(CIZIMLER)
    print("İllüstrasyonlar çiziliyor:")
    for no in secili:
        fig, ax = CIZIMLER[no]()
        kaydet(fig, ax, no)


if __name__ == "__main__":
    main()
