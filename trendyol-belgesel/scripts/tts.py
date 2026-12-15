"""Bölüm metinlerini seslendirir: audio/vo/bolum_N.mp3.

Motorlar (--motor):
  edge       (varsayılan) edge-tts, Microsoft'un Türkçe nöral sesleri. Hesap gerekmez.
             Resmi bir API değildir, ticari kullanım şartları net değildir (README'ye bak).
             İnternete websocket ile bağlanır; bazı bulut ortamlarında çalışmaz.
  espeak     espeak-ng, tamamen yerel ve ücretsiz. Robotik; yalnız taslak ve zamanlama için.
  elevenlabs ElevenLabs API. Ücretli hesap ve .env'de ELEVENLABS_API_KEY ile VOICE_ID gerekir.

Var olan mp3 dosyaları yeniden üretilmez; yenilemek için --zorla ver.
Motor değiştirdiysen eski dosyaları --zorla ile üzerine yaz.

    python scripts/tts.py --bolum 0                      # edge-tts, tr-TR-AhmetNeural
    python scripts/tts.py --ses tr-TR-EmelNeural --hiz +5%
    python scripts/tts.py --motor espeak --zorla         # yerel taslak ses
    python scripts/tts.py --motor elevenlabs             # ElevenLabs (hesap gerekir)
"""
import argparse
import asyncio
import os
import shutil
import subprocess
import sys
import tempfile

from ortak import KOK, calistir, plan_yukle, secili_bolumler, sure


def edge(metin, hedef, a):
    try:
        import edge_tts
    except ImportError:
        sys.exit("edge-tts kurulu değil: pip install edge-tts")

    async def calis():
        await edge_tts.Communicate(metin, a.ses, rate=a.hiz).save(str(hedef))

    asyncio.run(calis())


def espeak(metin, hedef, a):
    motor = shutil.which("espeak-ng") or shutil.which("espeak")
    if not motor:
        sys.exit("espeak-ng kurulu değil (Ubuntu: sudo apt install espeak-ng, macOS: brew install espeak-ng)")
    with tempfile.TemporaryDirectory() as t:
        wav = os.path.join(t, "ses.wav")
        subprocess.run([motor, "-v", "tr", "-s", str(a.espeak_hiz), "-g", "4", "-w", wav, metin],
                       check=True)
        calistir(["ffmpeg", "-i", wav, "-ar", "44100", "-ac", "1", "-b:a", "128k", str(hedef)])


def elevenlabs(metin, hedef, a):
    import requests
    from dotenv import load_dotenv

    load_dotenv(KOK / ".env")
    anahtar, ses_id = os.getenv("ELEVENLABS_API_KEY"), os.getenv("VOICE_ID")
    if not anahtar or not ses_id:
        sys.exit(".env içinde ELEVENLABS_API_KEY ve VOICE_ID yok (bkz. .env.example). "
                 "Anahtar asla dosyaya yazılmaz, ekrana basılmaz.")
    y = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{ses_id}",
                      params={"output_format": "mp3_44100_128"},
                      headers={"xi-api-key": anahtar, "Content-Type": "application/json"},
                      json={"text": metin, "model_id": a.model,
                            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75,
                                               "style": 0.15, "speed": 1.0,
                                               "use_speaker_boost": True}},
                      timeout=300)
    if y.status_code != 200:
        sys.exit(f"ElevenLabs hatası {y.status_code}: {y.text[:500]}")
    hedef.write_bytes(y.content)


MOTORLAR = {"edge": edge, "espeak": espeak, "elevenlabs": elevenlabs}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--motor", choices=MOTORLAR, default="edge")
    ap.add_argument("--bolum", help="ör. 0 ya da 0,1,2 (varsayılan: hepsi)")
    ap.add_argument("--ses", default="tr-TR-AhmetNeural", help="edge-tts sesi (ya da tr-TR-EmelNeural)")
    ap.add_argument("--hiz", default="+0%", help="edge-tts hızı, ör. -5%% ya da +5%%")
    ap.add_argument("--espeak-hiz", type=int, default=150, help="espeak-ng dakikadaki kelime")
    ap.add_argument("--model", default="eleven_multilingual_v2", help="ElevenLabs modeli")
    ap.add_argument("--zorla", action="store_true", help="var olan dosyaları yeniden üret")
    ap.add_argument("--kuru", action="store_true", help="seslendirmeden ne yapılacağını göster")
    a = ap.parse_args()

    toplam = 0
    for b in secili_bolumler(plan_yukle(), a.bolum):
        metin = (KOK / b["metin"]).read_text(encoding="utf-8").strip()
        hedef = KOK / b["ses"]
        if hedef.exists() and not a.zorla:
            print(f"Bölüm {b['no']}: zaten var, atlandı ({sure(hedef):.1f} sn)")
            continue
        toplam += len(metin)
        if a.kuru:
            print(f"Bölüm {b['no']}: {len(metin)} karakter -> {hedef.name} ({a.motor})")
            continue
        hedef.parent.mkdir(parents=True, exist_ok=True)
        MOTORLAR[a.motor](metin, hedef, a)
        print(f"Bölüm {b['no']}: {sure(hedef):.1f} sn ({a.motor})", flush=True)
    print(f"Toplam karakter: {toplam}")


if __name__ == "__main__":
    main()
