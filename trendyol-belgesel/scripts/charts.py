"""Grafik ve metin kartı sahnelerini 1920x1080 PNG olarak çizer: visuals/charts/sahne_XX.png.

Trendyol belgeseli. Tüm rakamlar script/arastirma.md'den gelir. Renk: lacivert zemin, amber vurgu.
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



def buyuk_sayi(no, sayi, alt, kaynak_metni, renk=AMBER, boyut=150):
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 620, sayi, ha="center", va="center", fontsize=boyut, weight="bold", color=renk)
    ax.text(960, 420, alt, ha="center", fontsize=40, color=KREM)
    kaynak(fig, kaynak_metni)
    kaydet(fig, no)


def liste_karti(no, baslik_metni, satirlar, kaynak_metni, alt=None):
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 900, baslik_metni, ha="center", fontsize=48, weight="bold", color=KREM)
    if alt:
        ax.text(960, 835, alt, ha="center", fontsize=26, color=GRI)
    n = len(satirlar)
    for i, (ad, aciklama) in enumerate(satirlar):
        y = 690 - i * (520 / max(n - 1, 1)) if n > 1 else 500
        ax.add_patch(FancyBboxPatch((420, y - 45), 1080, 90, boxstyle="round,pad=0,rounding_size=20",
                                    fc=LACIVERT_ACIK, ec="none"))
        ax.add_patch(Circle((480, y), 14, color=AMBER))
        ax.text(530, y, ad, va="center", fontsize=32, weight="bold", color=KREM)
        ax.text(1460, y, aciklama, va="center", ha="right", fontsize=21, color=GRI)
    kaynak(fig, kaynak_metni)
    kaydet(fig, no)


def siluet(ax, x, y, r=110):
    ax.add_patch(Circle((x, y + r * 0.55), r * 0.42, color=LACIVERT_ACIK))
    ax.add_patch(FancyBboxPatch((x - r * 0.75, y - r * 0.95), r * 1.5, r * 0.95,
                                boxstyle=f"round,pad=0,rounding_size={r * 0.6}", color=LACIVERT_ACIK))


def sahne_03():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 600, "TRENDYOL", ha="center", va="center", fontsize=170, weight="bold", color=KREM)
    ax.plot([710, 1210], [440, 440], color=AMBER, lw=6)
    ax.text(960, 370, "Küçük bir siteden dev pazaryerine", ha="center", va="center", fontsize=50, color=AMBER)
    kaydet(fig, 3)


def sahne_05():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 930, "Kuruluş · İstanbul, 2010", ha="center", fontsize=44, weight="bold", color=KREM)
    kisiler = [("Demet Mutlu", "Kurucu"), ("Evren Üçok", "Kurucu ortak*"), ("Begüm Tekin", "Kurucu ortak*")]
    for i, (ad, unvan) in enumerate(kisiler):
        x = 400 + i * 560
        ax.add_patch(FancyBboxPatch((x - 240, 220), 480, 580, boxstyle="round,pad=0,rounding_size=30",
                                    fc=LACIVERT, ec=AMBER, lw=3))
        siluet(ax, x, 560)
        ax.text(x, 360, ad, ha="center", fontsize=34, weight="bold", color=KREM)
        ax.text(x, 300, unvan, ha="center", fontsize=22, color=GRI)
    kaynak(fig, "Vikipedi (Trendyol, Demet Mutlu). *Vikipedi'deki kurucu ortak listesine göre")
    kaydet(fig, 5)


def sahne_10():
    buyuk_sayi(10, "728 milyon $", "Alibaba'nın kontrol hissesi anlaşması, Haziran 2018",
               "Alibaba açıklaması; Webrazzi (30.07.2018), Daily Sabah (30.06.2018)")


def sahne_12():
    fig = tuval()
    baslik(fig, "Alibaba ve Trendyol", "Açıklanan tutarlar, milyon dolar")
    ax = cizgi_eksen(fig, (0.12, 0.16, 0.78, 0.6))
    etiket = ["Haziran 2018\nkontrol hissesi", "2021\nsermaye artırımı", "Eylül 2023\nTürkiye yatırım sözü"]
    deger = [728, 350, 2000]
    renk = [AMBER, AMBER, GRI]
    ax.bar(etiket, deger, color=renk, width=0.55)
    for i, v in enumerate(deger):
        ax.text(i, v + 50, f"{v:,}".replace(",", ".") + (" (söz)" if i == 2 else ""), ha="center",
                fontsize=40, weight="bold", color=renk[i])
    ax.set_ylim(0, 2400)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.grid(False)
    ax.tick_params(axis="x", labelsize=26, colors=KREM)
    kaynak(fig, "Webrazzi (2018), Daily Sabah (2021), SCMP ve TechNode (Eylül 2023)")
    kaydet(fig, 12)


def sahne_13():
    iki_cubuk(13, "Üç yılda yirmi kattan fazla", "Değerleme, milyar dolar",
              ["2018\n(Alibaba anlaşması)", "Ağustos 2021"], [0.75, 16.5], [GRI, AMBER],
              "{:g}", "Global Venturing (2018, yaklaşık); TechCrunch, General Atlantic (2021)")


def sahne_14():
    liste_karti(14, "Ağustos 2021 yatırım turu: 1,5 milyar $",
                [("General Atlantic", "ABD'li yatırım şirketi"),
                 ("SoftBank Vision Fund 2", "ilk Türkiye yatırımı"),
                 ("ADQ", "Abu Dabi devlet fonu"),
                 ("Katar Yatırım Otoritesi", "Katar devlet fonu"),
                 ("Princeville Capital", "Yatırım şirketi")],
                "TechCrunch (09.08.2021), General Atlantic basın bülteni", alt="Değerleme: 16,5 milyar $")


def sahne_17():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 760, "Rekabet Kurulu, Temmuz 2023", ha="center", fontsize=44, color=KREM)
    ax.text(960, 580, "61.342.847 TL", ha="center", va="center", fontsize=140, weight="bold", color=KIRMIZI)
    ax.text(960, 420, "idari para cezası", ha="center", fontsize=40, color=KREM)
    ax.text(960, 320, "Gerekçe: algoritmaya müdahale ve satıcı verisiyle kendi ürünlerine avantaj",
            ha="center", fontsize=28, color=GRI)
    kaynak(fig, "Rekabet Kurumu duyurusu; Webrazzi, BloombergHT (27.07.2023)")
    kaydet(fig, 17)


SEHIRLER = {"İstanbul": (29.0, 41.0), "Berlin": (13.4, 52.5), "Riyad": (46.7, 24.7), "Dubai": (55.3, 25.2)}


def sahne_19():
    fig = tuval()
    baslik(fig, "Sınırların ötesi", "Berlin ofisi Mayıs 2022 · Suudi Arabistan ve BAE 2023 sonu")
    ax = fig.add_axes([0.08, 0.08, 0.84, 0.72], facecolor=LACIVERT)
    ax.set_xlim(0, 65)
    ax.set_ylim(15, 60)
    ax.set_aspect(1.1)
    ax.axis("off")
    ist = SEHIRLER["İstanbul"]
    for ad, (lon, lat) in SEHIRLER.items():
        if ad != "İstanbul":
            ax.annotate("", xy=(lon, lat), xytext=ist,
                        arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=4, mutation_scale=30,
                                        connectionstyle="arc3,rad=-0.2"))
        r = 1.6 if ad == "İstanbul" else 1.1
        ax.add_patch(Circle((lon, lat), r * 2, color=AMBER, alpha=0.25))
        ax.add_patch(Circle((lon, lat), r, color=AMBER if ad != "İstanbul" else KREM))
        yil = {"Berlin": "2022", "Riyad": "2023", "Dubai": "2023"}.get(ad, "")
        dx = {"Riyad": -3.5, "Dubai": 4.0}.get(ad, 0)
        ax.text(lon + dx, lat - 3.4, f"{ad} {yil}".strip(), ha="center", fontsize=26, color=KREM)
    kaynak(fig, "Tech.eu, Webrazzi (Mayıs 2022); Daily Sabah, Zawya (2023). Stilize harita, ölçekli değildir")
    kaydet(fig, 19)


def sahne_21():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 960, "Körfez'de Trendyol", ha="center", fontsize=46, weight="bold", color=KREM)
    kutular = [(520, "1 milyar $", "Suudi Arabistan'da\nilk yılın satış hacmi", AMBER),
               (1400, "2 milyar $", "Körfez'e üç yıllık\nyatırım planı (Kasım 2024)", GRI)]
    for x, sayi, aciklama, renk in kutular:
        ax.add_patch(FancyBboxPatch((x - 340, 200), 680, 620, boxstyle="round,pad=0,rounding_size=30",
                                    fc=LACIVERT_ACIK, ec=renk, lw=4))
        ax.text(x, 600, sayi, ha="center", va="center", fontsize=76, weight="bold", color=renk)
        ax.text(x, 380, aciklama, ha="center", va="center", fontsize=32, color=KREM, linespacing=1.4)
    kaynak(fig, "Şirket açıklamaları: The National (16.10.2024), AGBI (Kasım 2024)")
    kaydet(fig, 21)


def sahne_22():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 960, "Uber ve Trendyol Go, 2025", ha="center", fontsize=46, weight="bold", color=KREM)
    ax.add_patch(FancyBboxPatch((180, 220), 680, 640, boxstyle="round,pad=0,rounding_size=30",
                                fc=LACIVERT_ACIK, ec=AMBER, lw=4))
    ax.text(520, 690, "%85", ha="center", va="center", fontsize=130, weight="bold", color=AMBER)
    ax.text(520, 480, "~700 milyon $ nakit", ha="center", fontsize=38, color=KREM)
    ax.text(520, 380, "Anlaşma: 6 Mayıs 2025\nKapanış: 17 Haziran 2025", ha="center", va="center",
            fontsize=26, color=GRI, linespacing=1.5)
    satirlar = [("200 milyon+", "sipariş (2024)"), ("2 milyar $", "brüt sipariş hacmi"),
                ("90.000", "restoran ve market"), ("19.000", "kurye")]
    for i, (sayi, ad) in enumerate(satirlar):
        y = 760 - i * 150
        ax.text(1000, y, sayi, va="center", fontsize=50, weight="bold", color=AMBER)
        ax.text(1530, y, ad, va="center", fontsize=28, color=KREM)
    kaynak(fig, "Bloomberg (06.05.2025), Uber açıklaması (Investing.com), Uber 10-Q (Q2 2025)")
    kaydet(fig, 22)


def sahne_24():
    fig = tuval()
    baslik(fig, "Trendyol, 2010–2026")
    ax = fig.add_axes([0.05, 0.1, 0.9, 0.7], facecolor=LACIVERT)
    ax.set_xlim(date(2009, 6, 1), date(2026, 12, 31))
    ax.set_ylim(-3, 3)
    ax.axis("off")
    ax.axhline(0, color=GRI, lw=3)
    olaylar = [(date(2010, 6, 1), "İstanbul'da\nkuruluyor", 1),
               (date(2018, 1, 1), "Trendyol Express\nDolap", -1),
               (date(2018, 6, 1), "Alibaba\n728 milyon $", 1.8),
               (date(2021, 8, 9), "Decacorn\n16,5 milyar $", 1),
               (date(2022, 5, 30), "Berlin", -1.6),
               (date(2023, 7, 27), "Rekabet\ncezası", 2),
               (date(2023, 11, 1), "Körfez", -1),
               (date(2025, 6, 17), "Trendyol Go\nUber'e", 1.2),
               (date(2026, 2, 9), "Uber–Getir", -1.6)]
    for d, metin, h in olaylar:
        renk = AMBER if h > 0 else KREM
        ax.plot([d, d], [0, h * 0.8], color=GRI, lw=2)
        ax.plot(d, 0, "o", color=AMBER, ms=16)
        ax.text(d, h * 0.8 + (0.12 if h > 0 else -0.12), metin, ha="center",
                va="bottom" if h > 0 else "top", fontsize=20, color=renk)
    for yil in range(2010, 2027, 2):
        ax.text(date(yil, 1, 1), -2.8, str(yil), ha="center", fontsize=18, color=GRI)
    kaynak(fig, "script/arastirma.md")
    kaydet(fig, 24)


def sahne_26():
    fig = tuval()
    ax = bos_eksen(fig)
    ax.text(960, 640, "Türk şirketlerinin hikayeleri için", ha="center", fontsize=50, color=KREM)
    ax.add_patch(FancyBboxPatch((710, 380), 500, 130, boxstyle="round,pad=0,rounding_size=40",
                                fc=AMBER, ec="none"))
    ax.text(960, 445, "ABONE OL", ha="center", va="center", fontsize=54, weight="bold", color=LACIVERT)
    ax.text(960, 260, "Sizce Trendyol'un bir sonraki büyük adımı ne olacak? Yorumlarda yazın.",
            ha="center", fontsize=30, color=GRI)
    kaydet(fig, 26)


CIZIMLER = {
    1: lambda: buyuk_sayi(1, "16,5 milyar $", "Trendyol'a biçilen değer, Ağustos 2021",
                          "TechCrunch (09.08.2021), General Atlantic"),
    3: sahne_03, 5: sahne_05,
    6: lambda: liste_karti(6, "İlk yatırımcılar", [("Tiger Global", "ABD'li yatırım fonu"),
                                                   ("Kleiner Perkins", "ABD'li girişim sermayesi"),
                                                   ("EBRD", "Avrupa İmar ve Kalkınma Bankası")],
                           "Vikipedi (Trendyol)"),
    10: sahne_10, 12: sahne_12, 13: sahne_13, 14: sahne_14, 17: sahne_17, 19: sahne_19,
    21: sahne_21, 22: sahne_22, 24: sahne_24, 26: sahne_26,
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
