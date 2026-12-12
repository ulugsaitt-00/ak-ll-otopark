"""script/senaryo.md'yi '### Bölüm N' başlıklarından bölümlere ayırır.

Köşeli parantez içindeki kurgu notlarını çıkarır ve her bölümün okunacak metnini
script/bolumler/bolum_N.txt dosyasına yazar. Karakter sayılarını da raporlar
(ElevenLabs kotası karakterle hesaplanır).
"""
import re

from ortak import KOK

SENARYO = KOK / "script" / "senaryo.md"
HEDEF = KOK / "script" / "bolumler"


def bolumle(metin):
    parcalar = re.split(r"^### Bölüm (\d+):.*$", metin, flags=re.M)
    bolumler = {}
    for i in range(1, len(parcalar), 2):
        no = int(parcalar[i])
        govde = re.sub(r"\[[^\]]*\]", "", parcalar[i + 1])  # kurgu notları okunmaz
        paragraflar = [p.strip() for p in govde.split("\n") if p.strip()]
        bolumler[no] = "\n\n".join(paragraflar) + "\n"
    return bolumler


def main():
    HEDEF.mkdir(parents=True, exist_ok=True)
    bolumler = bolumle(SENARYO.read_text(encoding="utf-8"))
    toplam_k = toplam_s = 0
    for no, metin in sorted(bolumler.items()):
        (HEDEF / f"bolum_{no}.txt").write_text(metin, encoding="utf-8")
        k, s = len(metin.strip()), len(metin.split())
        toplam_k += k
        toplam_s += s
        print(f"Bölüm {no}: {s:4d} kelime, {k:5d} karakter")
    print(f"Toplam: {toplam_s} kelime, {toplam_k} karakter "
          f"(~{toplam_s / 140:.1f} dk, dakikada 140 kelimeyle)")


if __name__ == "__main__":
    main()
