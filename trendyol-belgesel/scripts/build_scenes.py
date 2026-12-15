"""Her sahne için sessiz bir video klibi üretir: build/sahneler/sahne_XX.mp4.

Süre: her bölümün süresi (seslendirme varsa mp3 süresi, yoksa plandaki süre) o
bölümdeki sahnelere eşit bölüştürülür. Kaynak önceliği:
  1. visuals/clips/sahne_XX.mp4 (görselden videoya klip, varsa) -> döngü/kırpma
  2. sahneler.json'daki PNG, yoksa visuals/ciz/sahne_XX.png -> Ken Burns
  3. Hiçbiri yoksa yer tutucu kart (build/yer_tutucu/) -> deneme kurgusu için

    python scripts/build_scenes.py            # tüm video
    python scripts/build_scenes.py --bolum 0  # yalnız Bölüm 0
"""
import argparse
import json

from ortak import (BUILD, FPS, GENISLIK, KOK, YUKSEKLIK, arac_kontrol, bolum_suresi,
                   calistir, plan_yukle, secili_bolumler)

ZOOM_AI = 0.12      # illüstrasyonlarda sahne boyunca %12 yakınlaşma
ZOOM_GRAFIK = 0.05  # grafik/kartlarda %5: kenardaki kaynak satırı kesilmesin


def ken_burns(girdi, cikti, saniye, hareket, zoom):
    kare = max(1, round(saniye * FPS))
    if hareket == "zoom_out":
        z = f"{1 + zoom}-{zoom}*on/{kare}"
    else:
        z = f"1+{zoom}*on/{kare}"
    vf = (f"scale={GENISLIK}:{YUKSEKLIK}:force_original_aspect_ratio=increase,"
          f"crop={GENISLIK}:{YUKSEKLIK},scale={GENISLIK * 2}:{YUKSEKLIK * 2},"
          f"zoompan=z='{z}':d={kare}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
          f":s={GENISLIK}x{YUKSEKLIK}:fps={FPS},format=yuv420p")
    calistir(["ffmpeg", "-i", str(girdi), "-vf", vf, "-frames:v", str(kare),
              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-an", str(cikti)])


def klip_uydur(girdi, cikti, saniye):
    vf = (f"scale={GENISLIK}:{YUKSEKLIK}:force_original_aspect_ratio=increase,"
          f"crop={GENISLIK}:{YUKSEKLIK},fps={FPS},format=yuv420p")
    calistir(["ffmpeg", "-stream_loop", "-1", "-i", str(girdi), "-t", f"{saniye:.3f}",
              "-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-an", str(cikti)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bolum", help="ör. 0 ya da 0,1 (varsayılan: hepsi)")
    a = ap.parse_args()
    arac_kontrol()

    plan = plan_yukle()
    hedef = BUILD / "sahneler"
    hedef.mkdir(parents=True, exist_ok=True)
    zaman_cizelgesi = []
    eksik_gorsel = []
    taslak_bolum = []

    for b in secili_bolumler(plan, a.bolum):
        toplam, ses_var = bolum_suresi(b)
        if not ses_var:
            taslak_bolum.append(b["no"])
        sahneler = [s for s in plan["sahneler"] if s["bolum"] == b["no"]]
        pay = toplam / len(sahneler)
        print(f"Bölüm {b['no']}: {toplam:.1f} sn {'(ses)' if ses_var else '(plan, ses yok)'}, "
              f"{len(sahneler)} sahne x {pay:.1f} sn")
        for s in sahneler:
            cikti = hedef / f"sahne_{s['no']:02d}.mp4"
            klip = KOK / s["klip"] if s.get("klip") else None
            gorsel = KOK / s["dosya"]
            if klip and klip.exists():
                klip_uydur(klip, cikti, pay)
                kaynak = s["klip"]
            else:
                cizim = KOK / "visuals" / "ciz" / f"sahne_{s['no']:02d}.png"
                if not gorsel.exists() and s["tur"] == "ai" and cizim.exists():
                    gorsel = cizim  # yapay zeka görseli yoksa kendi çizimimiz
                if not gorsel.exists():
                    from charts import yer_tutucu  # matplotlib yalnız gerektiğinde
                    gorsel = BUILD / "yer_tutucu" / f"sahne_{s['no']:02d}.png"
                    yer_tutucu(s["no"], s["ekranda"], gorsel)
                    eksik_gorsel.append(s["no"])
                ken_burns(gorsel, cikti, pay, s.get("hareket", "zoom_in"),
                          ZOOM_AI if s["tur"] == "ai" else ZOOM_GRAFIK)
                kaynak = str(gorsel.relative_to(KOK))
            zaman_cizelgesi.append({"sahne": s["no"], "bolum": b["no"], "sure": round(pay, 3),
                                    "klip": str(cikti.relative_to(KOK)), "kaynak": kaynak})
            print(f"  sahne {s['no']:02d}: {kaynak}")

    (BUILD / "zaman_cizelgesi.json").write_text(
        json.dumps(zaman_cizelgesi, ensure_ascii=False, indent=2), encoding="utf-8")
    if eksik_gorsel:
        print(f"Yer tutucu kullanılan sahneler: {eksik_gorsel} "
              "(script/promptlar/ ile üretip visuals/ai/ içine koy)")
    if taslak_bolum:
        print(f"Seslendirmesi olmayan bölümler (plan süresi kullanıldı): {taslak_bolum}")


if __name__ == "__main__":
    main()
