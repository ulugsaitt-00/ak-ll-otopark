"""Sahne kliplerini birleştirir, anlatımı ve müziği ekler, sesi -14 LUFS'a getirir.

Girdi: build/zaman_cizelgesi.json (build_scenes.py üretir), audio/vo/bolum_N.mp3,
       audio/music/ içindeki ilk ses dosyası (ya da --muzik).
Çıktı: out/trendyol.mp4 (ya da --bolum ile out/trendyol_bolum_0.mp4 gibi deneme dosyası)

Seslendirmesi olmayan bölüm için plan süresi kadar sessizlik konur (taslak kurgu).
Müzik anlatım boyunca döngüde çalar, ~%12 seviyede (yaklaşık -18 dB), son 3 sn'de söner.
Ses iki geçişli loudnorm ile -14 LUFS, -1 dBTP'ye normalize edilir.

    python scripts/assemble.py
    python scripts/assemble.py --bolum 0
    python scripts/assemble.py --muzik audio/music/sakin.mp3 --muzik-seviye 0.10
"""
import argparse
import json
import re

from ortak import (BUILD, KOK, OUT, arac_kontrol, bolum_suresi, calistir, plan_yukle,
                   secili_bolumler, sure)

HEDEF_LUFS, HEDEF_TP, HEDEF_LRA = -14, -1, 11
MUZIK_UZANTI = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"}


def videoyu_birlestir(klipler, cikti):
    liste = BUILD / "klipler.txt"
    liste.write_text("".join(f"file '{(KOK / k).as_posix()}'\n" for k in klipler), encoding="utf-8")
    calistir(["ffmpeg", "-f", "concat", "-safe", "0", "-i", str(liste), "-c", "copy", str(cikti)])


def anlatimi_birlestir(bolumler, cikti):
    girdiler, parcalar = [], []
    for i, b in enumerate(bolumler):
        saniye, ses_var = bolum_suresi(b)
        if ses_var:
            girdiler += ["-i", str(KOK / b["ses"])]
        else:
            girdiler += ["-f", "lavfi", "-t", f"{saniye:.3f}", "-i",
                         "anullsrc=channel_layout=stereo:sample_rate=48000"]
        parcalar.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]")
    filtre = ";".join(parcalar) + ";" + "".join(f"[a{i}]" for i in range(len(bolumler))) + \
        f"concat=n={len(bolumler)}:v=0:a=1[out]"
    calistir(["ffmpeg", *girdiler, "-filter_complex", filtre, "-map", "[out]",
              "-c:a", "pcm_s16le", str(cikti)])


def muzik_bul(arg):
    if arg:
        return KOK / arg
    klasor = KOK / "audio" / "music"
    adaylar = sorted(p for p in klasor.glob("*") if p.suffix.lower() in MUZIK_UZANTI)
    return adaylar[0] if adaylar else None


def karisim_filtresi(muzik, seviye, toplam):
    if not muzik:
        return "[1:a]anull[mix]"
    sonme = max(0.0, toplam - 3)
    return (f"[2:a]aresample=48000,volume={seviye},afade=t=out:st={sonme:.2f}:d=3[m];"
            f"[1:a][m]amix=inputs=2:duration=first:normalize=0[mix]")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bolum", help="ör. 0 (build_scenes.py ile aynı seçim olmalı)")
    ap.add_argument("--muzik", help="müzik dosyası (varsayılan: audio/music/ içindeki ilk dosya)")
    ap.add_argument("--muzik-seviye", type=float, default=0.12)
    a = ap.parse_args()
    arac_kontrol()

    plan = plan_yukle()
    bolumler = secili_bolumler(plan, a.bolum)
    secili_no = {b["no"] for b in bolumler}
    zc = json.loads((BUILD / "zaman_cizelgesi.json").read_text(encoding="utf-8"))
    klipler = [z["klip"] for z in zc if z["bolum"] in secili_no]
    if {z["bolum"] for z in zc if z["bolum"] in secili_no} != secili_no:
        raise SystemExit("Önce aynı --bolum seçimiyle scripts/build_scenes.py çalıştır.")

    OUT.mkdir(parents=True, exist_ok=True)
    video = BUILD / "video.mp4"
    anlatim = BUILD / "anlatim.wav"
    print("1/3 Klipler birleştiriliyor...")
    videoyu_birlestir(klipler, video)
    print("2/3 Anlatım birleştiriliyor...")
    anlatimi_birlestir(bolumler, anlatim)

    muzik = muzik_bul(a.muzik)
    toplam = sure(anlatim)
    girdiler = ["-i", str(video), "-i", str(anlatim)]
    if muzik:
        girdiler += ["-stream_loop", "-1", "-i", str(muzik)]
    karisim = karisim_filtresi(muzik, a.muzik_seviye, toplam)
    print(f"   müzik: {muzik if muzik else 'yok'}")

    # Loudnorm 1. geçiş: ölç
    olcum = calistir(["ffmpeg", "-hide_banner", *girdiler, "-filter_complex",
                      f"{karisim};[mix]loudnorm=I={HEDEF_LUFS}:TP={HEDEF_TP}:LRA={HEDEF_LRA}"
                      ":print_format=json[a]", "-map", "[a]", "-t", f"{toplam:.3f}",
                      "-f", "null", "-"], sessiz=False)
    m = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", olcum.stderr)[-1])
    if float(m["input_i"]) < -70:  # -inf: tamamen sessiz taslak (ses ve müzik yok)
        print("   uyarı: ses sessiz, normalize atlandı (taslak kurgu)")
        ln = "anull"
    else:
        ln = (f"loudnorm=I={HEDEF_LUFS}:TP={HEDEF_TP}:LRA={HEDEF_LRA}"
              f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
              f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
              f":offset={m['target_offset']}:linear=true")

    ad = "trendyol.mp4" if a.bolum is None else f"trendyol_bolum_{a.bolum.replace(',', '-')}.mp4"
    cikti = OUT / ad
    print("3/3 Ses karıştırılıp normalize ediliyor...")
    calistir(["ffmpeg", *girdiler, "-filter_complex",
              f"{karisim};[mix]{ln},aresample=48000[a]",
              "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
              "-shortest", "-movflags", "+faststart", str(cikti)])

    # Sonucu doğrula
    kontrol = calistir(["ffmpeg", "-hide_banner", "-i", str(cikti), "-map", "0:a",
                        "-af", "ebur128=peak=true", "-f", "null", "-"], sessiz=False)
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", kontrol.stderr)
    print(f"Bitti: {cikti.relative_to(KOK)}  süre {sure(cikti):.1f} sn, "
          f"video {sure(video):.1f} sn, anlatım {toplam:.1f} sn, "
          f"ses {lufs[-1] if lufs else '?'} LUFS")


if __name__ == "__main__":
    main()
