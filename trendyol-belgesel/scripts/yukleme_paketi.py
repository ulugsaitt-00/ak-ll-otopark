"""YouTube yükleme paketini üretir: teslim/youtube_yukleme.md.

Bölüm saatleri, render edilen videodaki gerçek seslendirme sürelerinden hesaplanır
(audio/vo/bolum_N.mp3). Metinler script/yayin/paket.json'dan, kaynaklar
script/arastirma.md'den, lisanslar KAYNAKLAR_VE_LISANSLAR.md'den gelir.
Ses ya da kurgu değişince bu betiği yeniden çalıştır.

    python scripts/yukleme_paketi.py
"""
import json

from ortak import KOK, plan_yukle, sure

TESLIM = KOK / "teslim"


def saat(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


def main():
    p = json.loads((KOK / "script" / "yayin" / "paket.json").read_text(encoding="utf-8"))
    bolumler = plan_yukle()["bolumler"]
    t, bolum_satirlari = 0.0, []
    for b, ad in zip(bolumler, p["bolum_adlari"]):
        bolum_satirlari.append(f"{saat(t)} {ad}")
        ses = KOK / b["ses"]
        t += sure(ses) if ses.exists() else b["plan_sure_sn"]
    video = TESLIM / p["video_dosyasi"]
    toplam = sure(video) if video.exists() else t

    aciklama = "\n".join([
        p["aciklama_giris"], "",
        "Bölümler", *bolum_satirlari, "",
        "Kaynaklar: " + p["kaynaklar_kisa"], "",
        "Görseller ve grafikler bu kanal için özel olarak çizildi; dış görsel, logo veya gerçek kişi "
        "görüntüsü kullanılmadı. " + p["ses_notu"], "",
        p["bagimsizlik_notu"], "",
        " ".join(p["hashtagler"]),
    ])
    lisans = (KOK / "KAYNAKLAR_VE_LISANSLAR.md").read_text(encoding="utf-8").split("\n", 1)[1].strip()
    kaynak = (KOK / "script" / "arastirma.md").read_text(encoding="utf-8").split("\n", 1)[1].strip()

    md = [
        f"# YouTube yükleme paketi: {p['proje']}", "",
        f"Video: `{p['video_dosyasi']}` ({saat(toplam)}, 1280x720). Küçük resim: `kucuk_resim.png` (1280x720).",
        "Yükleme, hesap ve yayın kararı kanal sahibine aittir; bu paket yalnızca hazır metinleri toplar.", "",
        "## Başlık seçenekleri", "",
        *[f"{i}. {b}" + ("  (önerilen)" if i == 1 else "") for i, b in enumerate(p["basliklar"], 1)], "",
        "## Açıklama (kopyala-yapıştır)", "", "```", aciklama, "```", "",
        "Bölüm saatleri bu taslağın seslendirme sürelerinden hesaplandı. Ses değişirse "
        "`python scripts/yukleme_paketi.py` ile yenile.", "",
        "## Etiketler", "", "```", ", ".join(p["etiketler"]), "```", "",
        "## YouTube ayarları", "",
        *[f"- {a}" for a in p["ayarlar"]], "",
        "## Görsel, ses ve müzik lisansları", "", lisans, "",
        "## Kaynaklar (doğrulanmış zaman çizelgesi)", "", kaynak, "",
    ]
    TESLIM.mkdir(exist_ok=True)
    hedef = TESLIM / "youtube_yukleme.md"
    hedef.write_text("\n".join(md), encoding="utf-8")
    print(f"Bitti: {hedef.relative_to(KOK)}  (video {saat(toplam)})")
    for s in bolum_satirlari:
        print("  " + s)


if __name__ == "__main__":
    main()
