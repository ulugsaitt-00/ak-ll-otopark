"""Anlatımdan Türkçe altyazı üretir: build/anlatim.wav -> out/trendyol.srt (faster-whisper).

assemble.py'den sonra çalıştır. İlk çalıştırmada Whisper modeli indirilir (ücretsiz).
Özel isimleri (Borançılı, Mubadala, Gültakan...) çıktıda elle düzelt.

    python scripts/subtitles.py --model small
"""
import argparse

from faster_whisper import WhisperModel

from ortak import BUILD, KOK, OUT


def zaman(t):
    ms = round(t * 1000)
    s, ms = divmod(ms, 1000)
    d, s = divmod(s, 60)
    sa, d = divmod(d, 60)
    return f"{sa:02d}:{d:02d}:{s:02d},{ms:03d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="small", help="tiny, base, small, medium, large-v3")
    a = ap.parse_args()
    ses = BUILD / "anlatim.wav"
    if not ses.exists():
        raise SystemExit("Önce scripts/assemble.py çalıştır (build/anlatim.wav gerekir).")
    model = WhisperModel(a.model, device="auto", compute_type="int8")
    parcalar, _ = model.transcribe(str(ses), language="tr", vad_filter=True)
    OUT.mkdir(parents=True, exist_ok=True)
    hedef = OUT / "trendyol.srt"
    with open(hedef, "w", encoding="utf-8") as f:
        for i, p in enumerate(parcalar, 1):
            f.write(f"{i}\n{zaman(p.start)} --> {zaman(p.end)}\n{p.text.strip()}\n\n")
    print(f"Bitti: {hedef.relative_to(KOK)}")


if __name__ == "__main__":
    main()
