"""Bölüm metinlerini ElevenLabs ile seslendirir: audio/vo/bolum_N.mp3.

Gerekenler: .env içinde ELEVENLABS_API_KEY ve VOICE_ID (bkz. .env.example).
Hesap ve abonelik kullanıcının kararıdır; bu betik yalnızca var olan anahtarı kullanır.
Var olan mp3 dosyaları yeniden üretilmez (kota harcamamak için); yenilemek için
dosyayı sil ya da --zorla ver.

Örnek:
    python scripts/tts.py --bolum 0          # yalnız Bölüm 0 (deneme)
    python scripts/tts.py                    # tüm bölümler
    python scripts/tts.py --model eleven_v4  # daha ifadeli model denemesi
"""
import argparse
import os
import sys

import requests
from dotenv import load_dotenv

from ortak import KOK, plan_yukle, secili_bolumler, sure

API = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bolum", help="ör. 0 ya da 0,1,2 (varsayılan: hepsi)")
    ap.add_argument("--model", default="eleven_multilingual_v2")
    ap.add_argument("--stability", type=float, default=0.5)
    ap.add_argument("--similarity", type=float, default=0.75)
    ap.add_argument("--style", type=float, default=0.15)
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--zorla", action="store_true", help="var olan dosyaları yeniden üret")
    ap.add_argument("--kuru", action="store_true", help="API'ye gitmeden ne yapılacağını göster")
    a = ap.parse_args()

    load_dotenv(KOK / ".env")
    anahtar = os.getenv("ELEVENLABS_API_KEY")
    ses_id = os.getenv("VOICE_ID")
    if not a.kuru and (not anahtar or not ses_id):
        sys.exit(".env içinde ELEVENLABS_API_KEY ve VOICE_ID yok. .env.example'ı .env olarak "
                 "kopyalayıp doldur. (Anahtar asla dosyaya yazılmaz, ekrana basılmaz.)")

    plan = plan_yukle()
    toplam_karakter = 0
    for b in secili_bolumler(plan, a.bolum):
        metin = (KOK / b["metin"]).read_text(encoding="utf-8").strip()
        hedef = KOK / b["ses"]
        if hedef.exists() and not a.zorla:
            print(f"Bölüm {b['no']}: zaten var, atlandı ({sure(hedef):.1f} sn)")
            continue
        toplam_karakter += len(metin)
        if a.kuru:
            print(f"Bölüm {b['no']}: {len(metin)} karakter seslendirilecek -> {hedef.name}")
            continue
        govde = {
            "text": metin,
            "model_id": a.model,
            "voice_settings": {
                "stability": a.stability,
                "similarity_boost": a.similarity,
                "style": a.style,
                "speed": a.speed,
                "use_speaker_boost": True,
            },
        }
        y = requests.post(API.format(voice_id=ses_id),
                          params={"output_format": "mp3_44100_128"},
                          headers={"xi-api-key": anahtar, "Content-Type": "application/json"},
                          json=govde, timeout=300)
        if y.status_code != 200:
            # Yanıt gövdesi anahtar içermez; yalnız hata mesajını göster.
            sys.exit(f"Bölüm {b['no']}: ElevenLabs hatası {y.status_code}: {y.text[:500]}")
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_bytes(y.content)
        print(f"Bölüm {b['no']}: {sure(hedef):.1f} sn, {len(metin)} karakter")
    print(f"Bu çalıştırmada harcanan/harcanacak karakter: {toplam_karakter}")


if __name__ == "__main__":
    main()
