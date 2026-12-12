"""Grafik ve metin kartı sahnelerini 1920x1080 PNG olarak çizer: visuals/charts/sahne_XX.png.

Tüm rakamlar script/arastirma.md'den gelir. Renk: lacivert zemin, amber vurgu.
Font: matplotlib ile gelen DejaVu Sans (Türkçe karakterleri tam gösterir).

    python scripts/charts.py            # hepsi
    python scripts/charts.py 16 25      # yalnız bu sahneler
"""
import sys
from datetime import date

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle  # noqa: E402

from ortak import KOK  # noqa: E402

LACIVERT = "#1B2A41"
LACIVERT_ACIK = "#2C3E5C"
AMBER = "#F2A541"
KREM = "#F4EDE1"
GRI = "#8A97AB"
KIRMIZI = "#E0573B"

HEDEF = KOK / "visuals" / "charts"
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "text.color": KREM, "axes.labelcolor": KREM,
    "xtick.color": GRI, "ytick.color": GRI,
    "axes.edgecolor": GRI, "font.size": 26,
})


def tuval():
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor=LACIVERT)
    return fig


def kaydet(fig, no):
    HEDEF.mkdir(parents=True, exist_ok=True)
    yol = HEDEF / f"sahne_{no:02d}.png"
    fig.savefig(yol, dpi=100, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"  {yol.relative_to(KOK)}")


def bos_eksen(fig):
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1920)
    ax.set_ylim(0, 1080)
    ax.axis("off")
    return ax


def cizgi_eksen(fig, rect=(0.1, 0.16, 0.82, 0.62)):
    ax = fig.add_axes(rect, facecolor=LACIVERT)
    for k in ("top", "right"):
        ax.spines[k].set_visible(False)
    ax.grid(axis="y", color=LACIVERT_ACIK, lw=1.5)
    ax.set_axisbelow(True)
    return ax


def baslik(fig, metin, alt=None):
    fig.text(0.1, 0.89, metin, fontsize=48, weight="bold", color=KREM)
    if alt:
        fig.text(0.1, 0.835, alt, fontsize=26, color=GRI)


def kaynak(fig, metin):
    fig.text(0.1, 0.05, f"Kaynak: {metin}", fontsize=18, color=GRI)


# --- Bölüm 0 -------------------------------------------------------------

def sahne_01():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 640, "11,8 milyar $", ha="center", va="center", fontsize=150,
            weight="bold", color=AMBER)
    ax.text(960, 440, "Getir'in değerlemesi, Mart 2022", ha="center", fontsize=40, color=KREM)
    kaynak(fig, "Bloomberg, Daily Sabah")
    kaydet(fig, 1)


def sahne_02():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(620, 600, "11,8", ha="center", va="center", fontsize=170, weight="bold", color=GRI)
    ax.plot([400, 840], [520, 690], color=KIRMIZI, lw=12, solid_capstyle="round")
    ax.annotate("", xy=(1180, 600), xytext=(930, 600),
                arrowprops=dict(arrowstyle="-|>", color=KREM, lw=6, mutation_scale=60))
    ax.text(1440, 600, "2,5", ha="center", va="center", fontsize=170, weight="bold", color=KIRMIZI)
    ax.text(960, 380, "milyar $  ·  Mart 2022 → Eylül 2023 (konuşulan tur)",
            ha="center", fontsize=36, color=KREM)
    kaynak(fig, "Bloomberg; Contrary Research, Wikipedia")
    kaydet(fig, 2)


def sahne_04():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 600, "GETİR", ha="center", va="center", fontsize=200, weight="bold", color=KREM)
    ax.plot([760, 1160], [430, 430], color=AMBER, lw=6)
    ax.text(960, 360, "10 dakikalık imparatorluk", ha="center", va="center", fontsize=54, color=AMBER)
    kaydet(fig, 4)


# --- Bölüm 1 -------------------------------------------------------------

def siluet(ax, x, y, r=110):
    ax.add_patch(Circle((x, y + r * 0.55), r * 0.42, color=LACIVERT_ACIK))
    ax.add_patch(FancyBboxPatch((x - r * 0.75, y - r * 0.95), r * 1.5, r * 0.95,
                                boxstyle=f"round,pad=0,rounding_size={r * 0.6}",
                                color=LACIVERT_ACIK))


def sahne_07():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 930, "Kurucular · Temmuz 2015", ha="center", fontsize=44, weight="bold", color=KREM)
    kisiler = [("Nazım Salur", "BiTaksi kurucusu"),
               ("Serkan Borançılı", "GittiGidiyor kurucu ortaklarından"),
               ("Tuncay Tütek", "Kurucu ortak")]
    for i, (ad, unvan) in enumerate(kisiler):
        x = 400 + i * 560
        ax.add_patch(FancyBboxPatch((x - 240, 220), 480, 580,
                                    boxstyle="round,pad=0,rounding_size=30",
                                    fc=LACIVERT, ec=AMBER, lw=3))
        siluet(ax, x, 560)
        ax.text(x, 360, ad, ha="center", fontsize=34, weight="bold", color=KREM)
        ax.text(x, 300, unvan, ha="center", fontsize=19, color=GRI, wrap=True)
    kaynak(fig, "Webtekno, Contrary Research")
    kaydet(fig, 7)


def sahne_09():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 900, "Getir, 2018", ha="center", fontsize=48, weight="bold", color=KREM)
    kartlar = [("3 milyon+", "toplam sipariş"), ("60", "dağıtım merkezi"), ("~600", "araç")]
    for i, (sayi, etiket) in enumerate(kartlar):
        x = 400 + i * 560
        ax.add_patch(FancyBboxPatch((x - 240, 300), 480, 440,
                                    boxstyle="round,pad=0,rounding_size=30",
                                    fc=LACIVERT_ACIK, ec="none"))
        ax.text(x, 560, sayi, ha="center", va="center", fontsize=72 if len(sayi) > 5 else 88, weight="bold", color=AMBER)
        ax.text(x, 400, etiket, ha="center", va="center", fontsize=32, color=KREM)
    kaynak(fig, "Contrary Research")
    kaydet(fig, 9)


# --- Bölüm 2 -------------------------------------------------------------

def sahne_12():
    fig = tuval()
    baslik(fig, "Tek bir siparişin maliyeti", "Temsili gösterim, ölçekli değildir")
    ax = cizgi_eksen(fig, (0.1, 0.14, 0.8, 0.62))
    kalemler = ["Depo kirası", "Kurye", "Motosiklet ve yakıt", "Paketleme", "Ürün maliyeti"]
    paylar = [1.2, 2.0, 1.0, 0.5, 4.0]
    sol = 0
    renkler = [AMBER, "#E8873A", "#D96B35", "#C4552F", GRI]
    for i, (k, p, r) in enumerate(zip(kalemler, paylar, renkler)):
        ax.barh(1, p, left=sol, color=r, height=0.55)
        yuk = 1.38 if i % 2 == 0 else 1.62  # komşu etiketler çakışmasın
        ax.plot([sol + p / 2] * 2, [1.28, yuk - 0.04], color=r, lw=2)
        ax.text(sol + p / 2, yuk, k, ha="center", fontsize=22, color=KREM)
        sol += p
    ax.barh(0, sol * 0.97, color=LACIVERT_ACIK, height=0.55, ec=KREM, lw=2)
    ax.text(sol * 0.97 / 2, 0, "Gelir: ürün fiyat farkı + teslimat ücreti",
            ha="center", va="center", fontsize=26, color=KREM)
    ax.set_yticks([0, 1], ["Gelir", "Maliyet"])
    ax.set_xticks([])
    ax.set_ylim(-0.6, 1.9)
    ax.grid(False)
    ax.spines["bottom"].set_visible(False)
    kaydet(fig, 12)


# --- Bölüm 3 ve 5: değerleme ---------------------------------------------

DEGERLEME = [(date(2021, 3, 26), 2.6, "Mar 2021"), (date(2021, 6, 1), 7.5, "Haz 2021"),
             (date(2022, 3, 1), 11.8, "Mar 2022"), (date(2023, 9, 1), 2.5, "Eyl 2023*")]


def degerleme_grafigi(no, dusus):
    fig = tuval()
    if dusus:
        baslik(fig, "Değerleme: 11,8'den 2,5'e", "Milyar dolar")
        veri = DEGERLEME
    else:
        baslik(fig, "Bir yılda dört kattan fazla", "Değerleme, milyar dolar")
        veri = DEGERLEME[:3]
    ax = cizgi_eksen(fig)
    x = [d for d, _, _ in veri]
    y = [v for _, v, _ in veri]
    ax.plot(x[:3], y[:3], color=AMBER, lw=7, marker="o", ms=20)
    if dusus:
        ax.plot(x[2:], y[2:], color=KIRMIZI, lw=7, marker="o", ms=20, ls="--")
    for d, v, etiket in veri:
        renk = KIRMIZI if (dusus and v == 2.5) else AMBER
        ax.annotate(f"{v:.1f}".replace(".", ","), (d, v), xytext=(-40 if v == 2.6 else 0, 28),
                    textcoords="offset points", ha="center", fontsize=40, weight="bold", color=renk)
    for d, v, etiket in veri:  # ay etiketi noktanın hemen altında
        ax.annotate(etiket, (d, v), xytext=(40 if v == 2.6 else 0, -22),
                    textcoords="offset points", ha="left" if v == 2.6 else "center",
                    va="top", fontsize=22, color=GRI)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.set_ylim(0, 14)
    ax.set_xlim(date(2021, 1, 1), date(2023, 12, 31) if dusus else date(2022, 6, 30))
    ax.yaxis.set_major_locator(plt.MultipleLocator(2))
    k = "Bloomberg, Anadolu Ajansı, Daily Sabah"
    if dusus:
        k += "; *konuşulan tur: Contrary Research, Wikipedia"
    kaynak(fig, k)
    kaydet(fig, no)


# --- Bölüm 4 ve 6: harita --------------------------------------------------

# Stilize harita: yaklaşık boylam/enlem; ABD ayrı bir kutuda.
ULKELER = {"Türkiye": (35, 39), "İngiltere": (-2, 53), "Hollanda": (5.3, 52.2),
           "Almanya": (10.5, 51), "Fransa": (2.3, 46.5), "İspanya": (-3.7, 40.3),
           "İtalya": (12.5, 42.8), "Portekiz": (-8.2, 39.6)}


def harita(no, yanan, baslik_metni, alt):
    fig = tuval()
    baslik(fig, baslik_metni, alt)
    ax = fig.add_axes([0.3, 0.1, 0.62, 0.7], facecolor=LACIVERT)
    ax.set_xlim(-12, 42)
    ax.set_ylim(34, 58)
    ax.set_aspect(1.3)
    ax.axis("off")
    for ad, (lon, lat) in ULKELER.items():
        acik = ad in yanan
        r = AMBER if acik else LACIVERT_ACIK
        ax.add_patch(Circle((lon, lat), 1.5 if ad != "Türkiye" else 2.4, color=r, alpha=0.35 if acik else 1))
        ax.add_patch(Circle((lon, lat), 0.7, color=r))
        ax.text(lon, lat - 2.2, ad, ha="center", fontsize=22, color=KREM if acik else GRI)
    # ABD kutusu
    ax2 = fig.add_axes([0.08, 0.3, 0.18, 0.3], facecolor=LACIVERT)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axis("off")
    ax2.add_patch(Rectangle((0, 0), 1, 1, fill=False, ec=GRI, lw=2, ls="--"))
    acik = "ABD" in yanan
    r = AMBER if acik else LACIVERT_ACIK
    ax2.add_patch(Circle((0.5, 0.55), 0.14, color=r, alpha=0.35 if acik else 1))
    ax2.add_patch(Circle((0.5, 0.55), 0.06, color=r))
    ax2.text(0.5, 0.2, "ABD", ha="center", fontsize=22, color=KREM if acik else GRI)
    kaynak(fig, "Wikipedia, Webtekno, CNBC (stilize harita, ölçekli değildir)")
    kaydet(fig, no)


# --- Bölüm 4 ve 5: çubuklar ----------------------------------------------

def iki_cubuk(no, baslik_metni, alt, etiketler, degerler, renkler, birim, kaynak_metni):
    fig = tuval()
    baslik(fig, baslik_metni, alt)
    ax = cizgi_eksen(fig, (0.2, 0.16, 0.6, 0.62))
    ax.bar(etiketler, degerler, color=renkler, width=0.55)
    for i, v in enumerate(degerler):
        ax.text(i, v * 1.03, birim.format(v).replace(".", ","), ha="center", va="bottom",
                fontsize=44, weight="bold", color=renkler[i])
    ax.set_ylim(0, max(degerler) * 1.25)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.grid(False)
    ax.tick_params(axis="x", labelsize=30, colors=KREM)
    kaynak(fig, kaynak_metni)
    kaydet(fig, no)


def sahne_22():
    fig = tuval()
    baslik(fig, "Ucuz para dönemi bitiyor", "Temsili gösterim: politika faizleri 2022'de hızla yükseldi")
    ax = cizgi_eksen(fig)
    x = list(range(0, 37))
    # 2020-2021 sıfıra yakın, 2022 boyunca hızlı artış, 2023'te yüksek düz seyir
    y = [0.25 if i < 26 else min(4.5, 0.25 + 4.25 * ((i - 26) / 9) ** 1.3) for i in x]
    ax.plot(x, y, color=AMBER, lw=7)
    ax.annotate("", xy=(33, 3.9), xytext=(26, 1.0),
                arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=6, mutation_scale=50))
    ax.set_xticks([0, 12, 24, 36], ["2020", "2021", "2022", "2023"])
    ax.set_yticks([])
    ax.set_ylim(0, 5.5)
    kaydet(fig, 22)


def sahne_29():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 960, "Uber–Getir anlaşması, Şubat 2026", ha="center", fontsize=46,
            weight="bold", color=KREM)
    kutular = [(520, "Yemek teslimatı", "%100", "335 milyon $ nakit", AMBER),
               (1400, "Market, perakende, su", "%15", "100 milyon $\nkalanı performansa bağlı,\nsonraki yıllarda", GRI)]
    for x, ad, pay, para, renk in kutular:
        ax.add_patch(FancyBboxPatch((x - 340, 180), 680, 640, boxstyle="round,pad=0,rounding_size=30",
                                    fc=LACIVERT_ACIK, ec=renk, lw=4))
        ax.text(x, 740, ad, ha="center", fontsize=36, color=KREM)
        ax.text(x, 560, pay, ha="center", va="center", fontsize=130, weight="bold", color=renk)
        ax.text(x, 330, para, ha="center", va="center", fontsize=32, color=KREM, linespacing=1.4)
    kaynak(fig, "Uber SEC 8-K ve basın bülteni (9 Şubat 2026)")
    kaydet(fig, 29)


def sahne_31():
    fig = tuval()
    baslik(fig, "Getir, 2015–2026")
    ax = fig.add_axes([0.05, 0.1, 0.9, 0.7], facecolor=LACIVERT)
    ax.set_xlim(date(2014, 6, 1), date(2026, 12, 31))
    ax.set_ylim(-3, 3)
    ax.axis("off")
    ax.axhline(0, color=GRI, lw=3)
    olaylar = [(date(2015, 7, 1), "İstanbul'da\nbaşlıyor", 1),
               (date(2019, 6, 1), "GetirBüyük", -1),
               (date(2021, 3, 26), "Unicorn\n2,6 milyar $", 1),
               (date(2021, 6, 15), "Londra, Avrupa", -1.6),
               (date(2022, 3, 1), "11,8 milyar $", 2),
               (date(2022, 12, 9), "Gorillas", -1),
               (date(2023, 6, 1), "Güney Avrupa'dan\nçıkış", 1),
               (date(2024, 4, 29), "UK, DE, NL, ABD'den\nçıkış", -1.6),
               (date(2024, 6, 24), "Şirket\nikiye bölünüyor", 2),
               (date(2026, 2, 9), "Uber\nanlaşması", -1),
               (date(2026, 6, 19), "Rekabet Kurulu\nonayı", 1.2)]
    for d, metin, h in olaylar:
        renk = AMBER if h > 0 else KREM
        ax.plot([d, d], [0, h * 0.8], color=GRI, lw=2)
        ax.plot(d, 0, "o", color=AMBER, ms=16)
        ax.text(d, h * 0.8 + (0.12 if h > 0 else -0.12), metin, ha="center",
                va="bottom" if h > 0 else "top", fontsize=19, color=renk)
    for yil in range(2015, 2027):
        ax.text(date(yil, 1, 1), -2.8, str(yil), ha="center", fontsize=17, color=GRI)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    kaynak(fig, "script/arastirma.md")
    kaydet(fig, 31)


def sahne_32():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 640, "Bir sonraki Türk şirketi hikayesi için", ha="center", fontsize=50, color=KREM)
    ax.add_patch(FancyBboxPatch((710, 380), 500, 130, boxstyle="round,pad=0,rounding_size=40",
                                fc=AMBER, ec="none"))
    ax.text(960, 445, "ABONE OL", ha="center", va="center", fontsize=54, weight="bold", color=LACIVERT)
    ax.text(960, 260, "Sizce Getir Avrupa'ya hiç açılmasaydı ne olurdu? Yorumlarda yazın.",
            ha="center", fontsize=30, color=GRI)
    kaydet(fig, 32)


CIZIMLER = {
    1: sahne_01, 2: sahne_02, 4: sahne_04, 7: sahne_07, 9: sahne_09, 12: sahne_12,
    16: lambda: degerleme_grafigi(16, dusus=False),
    18: lambda: harita(18, set(ULKELER) | {"ABD"}, "Kasım 2021'den 2022'ye: dokuz ülke",
                       "Türkiye'de 81 il; İngiltere 15, Hollanda 15, Almanya 7, ABD 3 şehir (Kasım 2021)"),
    21: lambda: iki_cubuk(21, "Gorillas'a biçilen değer", "Milyar dolar",
                          ["2021", "Aralık 2022\n(satın alma)"], [3.1, 1.2], [GRI, KIRMIZI],
                          "{:.1f}", "CNBC, Bloomberg (FT aktarımı); 2022 değeri yaklaşık"),
    22: sahne_22,
    23: lambda: iki_cubuk(23, "Getir İngiltere, 2022", "Milyon sterlin",
                          ["Ciro", "Vergi öncesi zarar"], [80, 168], [AMBER, KIRMIZI],
                          "{:.0f} milyon £", "City AM (Companies House hesapları)"),
    25: lambda: degerleme_grafigi(25, dusus=True),
    26: lambda: harita(26, {"Türkiye"}, "Nisan 2024: yalnız Türkiye kalıyor",
                       "İngiltere, Almanya, Hollanda ve ABD'den çıkış; bu pazarlar gelirin %7'si"),
    29: sahne_29, 31: sahne_31, 32: sahne_32,
}


def yer_tutucu(no, ekranda, yol):
    """Henüz üretilmemiş yapay zeka görseli için deneme kurgusunda kullanılan geçici kart."""
    fig = tuval()
    ax = bos_eksen(fig)
    ax.add_patch(Rectangle((60, 60), 1800, 960, fill=False, ec=GRI, lw=4, ls="--"))
    ax.text(960, 620, f"SAHNE {no:02d}", ha="center", fontsize=90, weight="bold", color=GRI)
    ax.text(960, 470, ekranda, ha="center", fontsize=40, color=KREM)
    ax.text(960, 360, "görsel henüz yok (yer tutucu)", ha="center", fontsize=28, color=GRI)
    yol.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(yol, dpi=100, facecolor=fig.get_facecolor())
    plt.close(fig)


def main():
    secili = [int(a) for a in sys.argv[1:]] or sorted(CIZIMLER)
    print("Grafikler çiziliyor:")
    for no in secili:
        if no not in CIZIMLER:
            sys.exit(f"Sahne {no} bir grafik/kart sahnesi değil.")
        CIZIMLER[no]()


if __name__ == "__main__":
    main()
