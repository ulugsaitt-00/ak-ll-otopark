# Kaynaklar ve lisanslar (taslak video)

Bu dosya `teslim/getir_taslak_720p.mp4` taslağındaki her ses ve görsel parçanın nereden geldiğini listeler.
Taslakta dışarıdan alınmış görsel, fotoğraf, müzik ya da logo **yoktur**; hepsi bu projede üretildi.

## Görseller

| Sahneler | Kaynak | Lisans / not |
|---|---|---|
| 1, 2, 4, 7, 9, 12, 16, 18, 21, 22, 23, 25, 26, 29, 31, 32 | `scripts/charts.py` ile kendi verimizden çizilen grafik ve metin kartları | Projenin kendi eseri. Rakamların kaynakları `script/arastirma.md` içinde ve her grafiğin altında |
| 3, 5, 6, 8, 10, 11, 13, 14, 15, 17, 19, 20, 24, 27, 28, 30 | `scripts/illustrasyonlar.py` ile sıfırdan çizilen düz vektör illüstrasyonlar | Projenin kendi eseri. Gerçek kişi yüzü, logo, marka rengi ya da gerçek bina yok; para görselleri gerçek banknot değil, genel şekil |
| Yazı tipi | DejaVu Sans (matplotlib ile gelir) | Bitstream Vera / DejaVu lisansı: serbest kullanım, ticari dahil |

`visuals/ai/sahne_XX.png` eklenirse kurgu çizim yerine onu kullanır; o zaman bu tabloya görselin linkini ve lisansını ekle.

### Denenen ama kullanılamayan stok görsel kaynakları (15 Aralık 2026)

- **Openverse** (CC0 ve kamu malı filtresiyle): anonim istekler 429 ile sınırlandı.
- **Wikimedia Commons** (API'den dosya sayfasının lisansı okunarak, yalnız CC0 / Public domain): ilk aramalar
  az ve uygun olmayan sonuç verdi, ardından Wikimedia istekleri robot politikası gereği reddetti
  (iletişim bilgisi içeren User-Agent istiyor). Hiçbir görsel indirilmedi, hiçbiri videoda yok.
- **Pexels, Pixabay**: bu çalışma ortamının ağından erişilemedi.

Kendi bilgisayarından CC0 görsel eklemek istersen: Openverse veya Commons'ta lisansı CC0 ya da "Public domain"
olan, insan yüzü ve logo içermeyen görseli indir, `visuals/ai/sahne_XX.png` olarak kaydet ve buraya
dosya sayfası linki + lisans + yazar satırı ekle.

## Ses

| Parça | Kaynak | Lisans / not |
|---|---|---|
| Anlatım (taslak) | espeak-ng 1.51, Türkçe ses, `python scripts/tts.py --motor espeak` | espeak-ng yazılımı GPL-3.0; ürettiği ses dosyası yazılım lisansına tabi değildir. Robotik; yalnız zamanlama ve taslak için |
| Anlatım (önerilen) | edge-tts, `tr-TR-AhmetNeural` | Hesap gerektirmez ama resmi bir API değildir; ticari kullanım şartları net değildir (README'ye bak). Bu ortamda çalıştırılamadı |
| Müzik | **Yok** | Hesapsız ve ticari kullanıma açık olduğu net bir kaynağa bu ortamdan ulaşılamadı; taslak müziksiz |
