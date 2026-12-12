"""Küçük resme yazıyı ekler: visuals/ai/kucuk_resim.png -> out/kucuk_resim.jpg (1280x720).

Yazı yapay zekaya yazdırılmaz; burada eklenir: "11,8 MİLYAR $" üstü çizili, altında "→ UBER".
Kalın sans-serif, beyaz yazı, siyah kontur. Logo yok.
"""
import sys

from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFont

from ortak import KOK, OUT

GIRDI = KOK / "visuals" / "ai" / "kucuk_resim.png"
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

    ust_yazi, alt_yazi = "11,8 MİLYAR $", "→ UBER"
    kutu = ciz.textbbox((0, 0), ust_yazi, font=ust_font, stroke_width=8)
    x = (G - (kutu[2] - kutu[0])) // 2
    ciz.text((x, 40), ust_yazi, font=ust_font, fill="white", stroke_width=8, stroke_fill="black")
    orta = 40 + (kutu[3] - kutu[1]) // 2 + 10
    ciz.line([(x - 10, orta), (x + kutu[2] - kutu[0] + 10, orta)], fill="black", width=26)
    ciz.line([(x - 10, orta), (x + kutu[2] - kutu[0] + 10, orta)], fill="#E0573B", width=14)

    kutu2 = ciz.textbbox((0, 0), alt_yazi, font=alt_font, stroke_width=10)
    ciz.text(((G - (kutu2[2] - kutu2[0])) // 2, 200), alt_yazi, font=alt_font,
             fill="white", stroke_width=10, stroke_fill="black")

    OUT.mkdir(parents=True, exist_ok=True)
    hedef = OUT / "kucuk_resim.jpg"
    img.save(hedef, quality=92)
    print(f"Bitti: {hedef.relative_to(KOK)}")


if __name__ == "__main__":
    main()
