# YouTube yükleme paketi: Getir belgeseli

Video: `getir_taslak_720p.mp4` (12:34, 1280x720). Küçük resim: `kucuk_resim.png` (1280x720).
Yükleme, hesap ve yayın kararı kanal sahibine aittir; bu paket yalnızca hazır metinleri toplar.

## Başlık seçenekleri

1. Getir'e Ne Oldu? 11,8 Milyar Dolardan Uber'e  (önerilen)
2. Getir'in Yükselişi ve Düşüşü: 10 Dakikalık İmparatorluk
3. Dünyayı Fethetmeye Giden Türk Girişimi Neden Geri Döndü?

## Açıklama (kopyala-yapıştır)

```
Mart 2022'de değeri 11,8 milyar dolardı. 2026'da yemek işi Uber'e 335 milyon dolara satıldı. Getir'in İstanbul'daki küçük depolardan Avrupa'ya ve tekrar Türkiye'ye uzanan hikayesi.

Bölümler
00:00 Giriş
00:57 Taksiden markete
02:14 On dakika makinesi
03:37 Pandemi ve para yağmuru
05:13 Dünyaya açılış
06:46 Müzik durunca
08:26 Geri çekilme
10:07 Son perde: Uber
11:38 Kapanış

Kaynaklar: Uber SEC 8-K (Şubat 2026) ve Q3 2026 sunumu, Bloomberg, Financial Times, CNBC, Daily Sabah, Anadolu Ajansı, City AM, Webrazzi, Webtekno, Contrary Research, The Next Web, TBMag, Grocery Gazette.

Görseller ve grafikler bu kanal için özel olarak çizildi; dış görsel, logo veya gerçek kişi görüntüsü kullanılmadı. Seslendirmede yapay zeka (metin okuma) aracı kullanılmıştır.

Bu video bağımsız bir anlatımdır; Getir, Uber veya Mubadala ile bir bağlantısı yoktur. Dava kısmındaki ifadeler tarafların iddialarıdır; mahkeme kararı değildir.

#Getir #Girişim #İşDünyası
```

Bölüm saatleri bu taslağın seslendirme sürelerinden hesaplandı. Ses değişirse `python scripts/yukleme_paketi.py` ile yenile.

## Etiketler

```
getir, getir hikayesi, getir ne oldu, getir uber, uber getir satın aldı, türk girişimi, türk şirketleri, startup belgesel, iş belgeseli, nazım salur, mubadala, hızlı teslimat, gorillas, trendyol go, decacorn, unicorn şirket, girişimcilik, ekonomi belgesel
```

## YouTube ayarları

- Kitle: Çocuklar için yapılmamıştır.
- Değiştirilmiş veya yapay içerik: Hayır. Görseller gerçekçi değil, illüstrasyon ve grafiktir; gerçek bir kişiyi bir şey yaparken göstermez. Gerçekçi bir klip eklenirse Evet işaretle.
- Kategori: Eğitim (alternatif: Bilim ve Teknoloji).
- Dil: Türkçe. Altyazı: `python scripts/subtitles.py` ile üretilen `out/getir.srt` (isimleri kontrol et).
- Bitiş ekranı: son 20 saniyeye abone ol ve bir sonraki video kartı.
- Taslak uyarısı: bu sürümün sesi espeak-ng ile üretilmiş taslak sestir ve müzik yoktur. Yayından önce sesi edge-tts veya ElevenLabs ile yenile (README).

## Görsel, ses ve müzik lisansları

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

## Kaynaklar (doğrulanmış zaman çizelgesi)

Kaynak: Claude Doc, bölüm 1. Güncel durum 12 Aralık 2026 itibarıyla kontrol edildi.

| Tarih | Olay | Kaynak |
|---|---|---|
| 2013 | Nazım Salur BiTaksi'yi kuruyor | Webtekno, Contrary Research |
| Temmuz 2015 | Getir İstanbul'da hizmete başlıyor. Kurucular: Nazım Salur, Serkan Borançılı (GittiGidiyor kurucu ortaklarından), Tuncay Tütek | Webtekno, Contrary Research |
| 2017 ortası | Depoların çoğu franchise sistemine geçiyor, kuryeler kamyonetten motosiklet ve bisiklete geçiyor | Contrary Research |
| 2018 | 3 milyondan fazla toplam sipariş, yaklaşık 600 araç, 60 dağıtım merkezi | Contrary Research |
| Haziran 2019 | GetirBüyük açılıyor (yaklaşık 4.000 ürün) | Wikipedia (Webrazzi alıntısı) |
| Aralık 2019 | Aylık sipariş yaklaşık 1,5 milyon; 2019 satışları 120 milyon $ | Wikipedia |
| Ocak 2020 | 38 milyon $ yatırım; Michael Moritz destek veriyor | Contrary Research, Wikipedia (FT alıntısı) |
| Mart 2021 | 300 milyon $, 2,6 milyar $ değerleme; Sequoia ve Tiger Global. Unicorn oluyor | Bloomberg (26.03.2021), Webrazzi |
| Haziran 2021 | 555 milyon $, 7,5 milyar $ değerleme | Anadolu Ajansı, Daily Sabah |
| 2021 | Londra, ardından Amsterdam, Berlin, Paris | Webtekno |
| Temmuz / Kasım 2021 | İspanyol Blok ve İngiliz Weezy satın alınıyor | Wikipedia |
| Kasım 2021 | 81 il, İngiltere'de 15, Hollanda'da 15, Almanya'da 7, ABD'de 3 şehir | Wikipedia |
| Mart 2022 | 768 milyon $ Seri E, lider yatırımcı Mubadala, değerleme 11,8 milyar $ | Bloomberg, Daily Sabah |
| 9 Aralık 2022 | Gorillas satın alınıyor; FT'ye göre Gorillas'a biçilen değer yaklaşık 1,2 milyar $ (2021'de 3,1 milyar $). Getir o sırada 9 ülkede | CNBC, Bloomberg |
| 2022 (İngiltere) | Ciro 80 milyon £, vergi öncesi zarar 168 milyon £ | City AM (04.06.2024, Companies House hesapları) |
| Haziran 2023 | İspanya, İtalya, Portekiz'den çıkış; Fransa'da faaliyet durduruluyor. n11'in tüm hisseleri alınıyor | Wikipedia, Webrazzi (02.06.2023) |
| Temmuz 2023 | Basına göre ayda 100 milyon $'ı aşan nakit yakımı | Contrary Research (basın aktarımı) |
| Eylül 2023 | Konuşulan yeni tur: 500 milyon $, 2,5 milyar $ değerleme | Contrary Research, Wikipedia |
| 2023 sonbaharı | ABD'de FreshDirect satın alınıyor | Contrary Research, Wikipedia |
| 29 Nisan 2024 | İngiltere, Almanya, Hollanda ve ABD'den çıkış; bu pazarlar gelirin %7'si. İngiltere'de yaklaşık 1.500 iş risk altında | CNBC, Grocery Gazette |
| 24 Haziran 2024 | Şirket ikiye bölünüyor. Mubadala 250 milyon $'a kadar para koyuyor, Türkiye yemek ve market işinin çoğunluk sahibi oluyor; CEO Batuhan Gültakan. Kalan işler (FreshDirect, GetirFinans, BiTaksi, GetirDrive vb.) Salur tarafına ayrılacak | Daily Sabah |
| 6 Mayıs 2025 | n11, Abu Dabi merkezli DMSF Holding'e geçiyor (Rekabet Kurulu onayı) | Log |
| Mayıs 2025 | Uber, Trendyol Go'nun çoğunluğunu 700 milyon $'a alıyor | TBMag |
| 8-9 Şubat 2026 | Uber anlaşması: yemek işinin %100'ü 335 milyon $ nakit; market, perakende ve su işinin %15'i 100 milyon $, kalanı performansa bağlı olarak sonraki yıllarda. Yemek işinin 2025 sipariş hacmi 1 milyar $'ın üstünde, sabit kurla %50+ büyüme | Uber SEC 8-K, Uber basın bülteni |
| 13 Şubat 2026 | Salur ve Borançılı, Londra Yüksek Mahkemesi'nde Mubadala'ya en az 700 milyon $'lık dava açıyor. İddia: 2024'te söz verilen varlıklar, özellikle 510 milyon $ değerlenen GetirFinans, devredilmedi; yalnızca FreshDirect ve n11 devredildi | Daily Sabah (FT aktarımı) |
| 19 Haziran 2026 | Rekabet Kurulu şartlı onay veriyor: Uber Türkiye'ye toplam 500 milyon $ yatırım yapacak | The Next Web |
| 2026 3. çeyrek | Uber anlaşmanın kapandığını ve entegrasyonun sürdüğünü açıklıyor | Uber Q3 2026 sunum metni (04.11.2026) |
| Toplam | Getir'in topladığı toplam yatırım yaklaşık 2,4 milyar $ | TBMag |

## Doğrulanamayanlar (senaryoda kullanılmadı)

- Kesin kuruluş günü (kaynaklar yalnızca 2015 ve Temmuz 2015 hizmet başlangıcı diyor).
- Eylül 2024'te Mubadala'nın Getir'in tamamını aldığı bilgisi yalnızca Wikipedia'da var.
- Londra'daki davanın sonucu: son haberlerde bir karar ya da uzlaşma yok.
- GetirFinans ve BiTaksi'nin bugünkü sahipliği net değil.
- 2021 öncesi ilk yatırımların tutarları kaynaklar arasında tutarsız.
