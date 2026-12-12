"""Betiklerin ortak yardımcıları: yollar, sahne planı, ffmpeg/ffprobe çağrıları."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
SAHNELER_JSON = KOK / "script" / "sahneler.json"
BUILD = KOK / "build"
OUT = KOK / "out"

GENISLIK, YUKSEKLIK, FPS = 1920, 1080, 30


def plan_yukle():
    with open(SAHNELER_JSON, encoding="utf-8") as f:
        return json.load(f)


def arac_kontrol():
    eksik = [a for a in ("ffmpeg", "ffprobe") if shutil.which(a) is None]
    if eksik:
        sys.exit(f"Eksik araç: {', '.join(eksik)}. Kurulum: macOS 'brew install ffmpeg', "
                 "Ubuntu 'sudo apt install ffmpeg', Windows 'winget install ffmpeg'.")


def calistir(komut, sessiz=True):
    """ffmpeg komutunu çalıştırır; hata olursa çıktının sonunu gösterip durur."""
    if sessiz and komut[0] == "ffmpeg":
        komut = [komut[0], "-hide_banner", "-loglevel", "error", "-y"] + komut[1:]
    sonuc = subprocess.run(komut, capture_output=True, text=True)
    if sonuc.returncode != 0:
        print(" ".join(str(k) for k in komut), file=sys.stderr)
        print(sonuc.stderr[-3000:], file=sys.stderr)
        sys.exit(f"Komut başarısız: {komut[0]}")
    return sonuc


def sure(dosya):
    """Medya dosyasının süresi (saniye)."""
    s = calistir(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                  "-of", "default=nw=1:nk=1", str(dosya)])
    return float(s.stdout.strip())


def bolum_suresi(bolum):
    """Bölümün süresi: seslendirme varsa onun süresi, yoksa plandaki süre (taslak).

    Dönüş: (saniye, ses_var_mi)
    """
    ses = KOK / bolum["ses"]
    if ses.exists():
        return sure(ses), True
    return float(bolum["plan_sure_sn"]), False


def secili_bolumler(plan, bolum_arg):
    bolumler = plan["bolumler"]
    if bolum_arg is None:
        return bolumler
    istenen = {int(b) for b in str(bolum_arg).split(",")}
    return [b for b in bolumler if b["no"] in istenen]
