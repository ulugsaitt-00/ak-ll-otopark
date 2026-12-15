"""Küçük resme yazıyı ekler -> teslim/kucuk_resim.png (1280x720).

Arka plan: visuals/ai/kucuk_resim.png varsa o, yoksa visuals/ciz/kucuk_resim.png
(scripts/illustrasyonlar.py kucuk_resim ile çizilir).

Yazı yapay zekaya yazdırılmaz; script/yayin/paket.json'daki kucuk_resim_ust/alt alanlarından eklenir.
Kalın sans-serif, beyaz yazı, siyah kontur. Logo yok.
"""
import json
import sys

from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFont

from ortak import KOK

TESLIM = KOK / "teslim"
GIRDI = KOK / "visuals" / "ai" / "kucuk_resim.png"
if not GIRDI.exists():
    GIRDI = KOK / "visuals" / "ciz" / "kucuk_resim.png"
G, Y = 1280, 720


def main():
    if not GIRDI.exists():
        sys.exit(f"{GIRDI.relative_to(KOK)} yok. Prompt: script/yayin/kucuk_resim.md")
    img = Image.open(GIRDI).convert("RGB")
    oran = max(G / img.width, Y / img.height)
    img = img.resize((round(img.width * oran), round(img.height * oran)), Image.LANCZOS)
    sol, ust = (img.width - G) // 2, (img.height - Y) // 2
    img = img.crop((sol, ust, sol + G, ust + Y))

    font_yolu = font_manager.findfont(font_manager.FontProperties(family="DejaVu Sans", weight="bold"))
    ciz = ImageDraw.Draw(img)
    ust_font = ImageFont.truetype(font_yolu, 110)
    alt_font = ImageFont.truetype(font_yolu, 150)

    ayar = json.loads((KOK / "script" / "yayin" / "paket.json").read_text(encoding="utf-8"))
    ust_yazi, alt_yazi = ayar["kucuk_resim_ust"], ayar["kucuk_resim_alt"]
    ustu_cizili = ayar.get("kucuk_resim_ustu_cizili", False)
    kutu = ciz.textbbox((0, 0), ust_yazi, font=ust_font, stroke_width=8)
    x = (G - (kutu[2] - kutu[0])) // 2
    ciz.text((x, 40), ust_yazi, font=ust_font, fill="white", stroke_width=8, stroke_fill="black")
    orta = 40 + (kutu[3] - kutu[1]) // 2 + 10
    if ustu_cizili:
        ciz.line([(x - 10, orta), (x + kutu[2] - kutu[0] + 10, orta)], fill="black", width=13)
        ciz.line([(x - 10, orta), (x + kutu[2] - kutu[0] + 10, orta)], fill="#E0573B", width=7)

    kutu2 = ciz.textbbox((0, 0), alt_yazi, font=alt_font, stroke_width=10)
    ciz.text(((G - (kutu2[2] - kutu2[0])) // 2, 200), alt_yazi, font=alt_font,
             fill="white", stroke_width=10, stroke_fill="black")

    TESLIM.mkdir(parents=True, exist_ok=True)
    hedef = TESLIM / "kucuk_resim.png"
    img.save(hedef, optimize=True)
    print(f"Bitti: {hedef.relative_to(KOK)}")


if __name__ == "__main__":
    main()
