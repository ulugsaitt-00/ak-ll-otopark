# trendyol-belgesel

Kanalın ikinci videosu: Trendyol'un kuruluşundan Türkiye'nin ilk decacorn'una ve Trendyol Go'nun Uber'e satışına.
Türkçe, yüzsüz, 1920x1080, 30 fps. Hat Getir belgeselinden kopyalandı; senaryo ve araştırma bu projeye özgü.
Proje kuralları: [CLAUDE.md](CLAUDE.md).

## Klasörler

```
script/
  senaryo.md            seslendirme metni (### Bölüm 0-8)
  bolumler/bolum_N.txt  okunacak metin, kurgu notları çıkarılmış (bolumle.py üretir)
  sahneler.json         26 sahne: bölüm, tür (ai/grafik/kart), dosya, hareket, prompt
  sahne_listesi.md      sahne tablosu, okunabilir hali
  promptlar/            12 yapay zeka görsel promptu, stil eki dahil
  arastirma.md          kaynaklı zaman çizelgesi ve doğrulanamayanlar
  yayin/                başlıklar, açıklama, etiketler, küçük resim
audio/vo/               bolum_0.mp3 ... bolum_8.mp3 (tts.py)
audio/music/            telifsiz müzik (YouTube Ses Kitaplığı)
visuals/ai/             üretilen illüstrasyonlar: sahne_03.png ...
visuals/charts/         grafik ve kartlar (charts.py)
visuals/clips/          isteğe bağlı görselden video klipleri: sahne_03.mp4 ...
scripts/                betikler (aşağıda)
build/, out/            ara dosyalar ve sonuç (git'e girmez)
```

## Kurulum

ffmpeg ve Python 3.10+ gerekir.

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env   # ElevenLabs anahtarı ve ses kimliği (hesap açtıysan)
```

## İş akışı

1. `python scripts/bolumle.py`: senaryoyu bölümlere ayırır, kelime ve karakter sayar.
2. Seslendirme: `python scripts/tts.py --bolum 0` ile önce yalnız Bölüm 0'ı üret, beğenince tümünü.
   Motor seçimi aşağıda (Seslendirme bölümü).
3. Görseller: `script/promptlar/sahne_XX.txt` dosyalarını görsel aracında üret,
   `visuals/ai/sahne_XX.png` olarak kaydet. İsteğe bağlı klip: `visuals/clips/sahne_XX.mp4`.
4. `python scripts/charts.py`: 14 grafik ve metin kartını çizer.
   `python scripts/illustrasyonlar.py`: yapay zeka görseli olmayan 12 sahne için kendi çizimlerimiz
   (`visuals/ciz/`). `visuals/ai/` içinde görsel varsa kurgu onu tercih eder.
5. `./kurgu.sh 0`: yalnız Bölüm 0'ın deneme kurgusu -> `out/trendyol_bolum_0.mp4`.
6. `./kurgu.sh`: tüm video -> `out/trendyol.mp4`. Müzik için `audio/music/` içine bir dosya koy
   ya da `MUZIK=audio/music/parca.mp3 ./kurgu.sh`.
7. `python scripts/subtitles.py`: `out/trendyol.srt`; özel isimleri elle düzelt.
8. `python scripts/thumbnail.py`: `visuals/ai/kucuk_resim.png` üzerine yazıyı ekler.
9. Videoyu baştan sona izle (rakam, telaffuz, logo kaçağı), sonra YouTube'a sen yükle.

Eksik parçalarla da kurgu çalışır: seslendirmesi olmayan bölüm plan süresi kadar sessiz kalır,
görseli olmayan sahneye "SAHNE XX" yer tutucusu konur. Böylece zamanlama baştan denenebilir.

## Seslendirme

`scripts/tts.py --motor ...`:

| Motor | Hesap | Kalite | Not |
|---|---|---|---|
| `edge` (varsayılan) | Gerekmez | İyi, doğal nöral ses (`tr-TR-AhmetNeural`, `tr-TR-EmelNeural`) | `pip install edge-tts`. Microsoft Edge'in sesli okuma hizmetini kullanır; **resmi bir API değildir ve ticari kullanım şartları net değildir.** Para kazanan bir kanalda risklidir. Websocket kullandığı için bazı bulut ortamlarında çalışmaz; kendi bilgisayarında çalışır |
| `espeak` | Gerekmez | Robotik | Tamamen yerel ve ücretsiz. Yalnız taslak ve zamanlama için |
| `elevenlabs` | Ücretli hesap | En doğal | `.env` içinde `ELEVENLABS_API_KEY` ve `VOICE_ID`. Ticari kullanım Starter ve üstü planlara dahil |

Kanal para kazanmaya başlayacaksa ileride ElevenLabs'e (ya da lisansı açık başka bir TTS'e) geçmek
en güvenli yol: `python scripts/tts.py --motor elevenlabs --zorla`, sonra `./kurgu.sh`.
Motor değiştirince eski mp3'leri `--zorla` ile yenile; süreler değişeceği için kurgu yeniden çalışmalı.

## Kaynaklar ve lisanslar

Videodaki her görsel ve sesin kaynağı: [KAYNAKLAR_VE_LISANSLAR.md](KAYNAKLAR_VE_LISANSLAR.md).

## Kurgu ayrıntıları

- Bölüm süresi seslendirme süresidir; o bölümün sahnelerine eşit bölüştürülür.
- Ken Burns: illüstrasyonlarda %12, grafiklerde %5 yakınlaşma; tek/çift sahne yön değiştirir.
- Müzik döngüde çalar, `--muzik-seviye 0.12` (yaklaşık -18 dB), son 3 sn'de söner.
- Ses iki geçişli loudnorm ile -14 LUFS / -1 dBTP; betik sonucu ölçüp yazdırır.
