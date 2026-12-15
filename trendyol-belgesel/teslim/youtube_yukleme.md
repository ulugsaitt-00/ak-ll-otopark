# YouTube yükleme paketi: Trendyol belgeseli

Video: `trendyol_taslak_720p.mp4` (10:25, 1280x720). Küçük resim: `kucuk_resim.png` (1280x720).
Yükleme, hesap ve yayın kararı kanal sahibine aittir; bu paket yalnızca hazır metinleri toplar.

## Başlık seçenekleri

1. Trendyol Nasıl Türkiye'nin İlk Decacorn'u Oldu?  (önerilen)
2. Bir Moda Sitesinden 16,5 Milyar Dolara: Trendyol'un Hikayesi
3. Alibaba, Rekabet Cezası ve Uber: Trendyol'un Büyüme Hikayesi

## Açıklama (kopyala-yapıştır)

```
2010'da sınırlı süreli indirimlerle başlayan bir moda sitesi, 2021'de 16,5 milyar dolar değerlemeyle Türkiye'nin ilk decacorn'u oldu. Pazaryerine dönüşüm, Alibaba ortaklığı, Rekabet Kurulu cezası, Körfez ve Avrupa açılımı ve Trendyol Go'nun Uber'e satışı.

Bölümler
00:00 Giriş
00:35 Sınırlı süreli indirim
01:51 Pazaryerine dönüşüm
03:14 Doğudan gelen ortak
04:23 Türkiye'nin ilk decacorn'u
05:52 Kuralın hakemi
07:11 Sınırların ötesi
08:28 Uber ve Trendyol Go
09:39 Kapanış

Kaynaklar: Rekabet Kurumu kararı, Uber 10-Q raporları, General Atlantic, TechCrunch, Bloomberg, Daily Sabah, Webrazzi, Global Venturing, Invest in Türkiye, Tech.eu, The National, Zawya, AGBI, SCMP, TechNode, BloombergHT, Cumhuriyet.

Görseller ve grafikler bu kanal için özel olarak çizildi; dış görsel, logo veya gerçek kişi görüntüsü kullanılmadı. Seslendirmede yapay zeka (metin okuma) aracı kullanılmıştır.

Bu video bağımsız bir anlatımdır; Trendyol, Alibaba veya Uber ile bir bağlantısı yoktur. Rekabet Kurulu kısmı kurulun kararını aktarır; şirketin itirazının sonucu bu videoda yer almaz.

#Trendyol #Girişim #İşDünyası
```

Bölüm saatleri bu taslağın seslendirme sürelerinden hesaplandı. Ses değişirse `python scripts/yukleme_paketi.py` ile yenile.

## Etiketler

```
trendyol, trendyol hikayesi, trendyol belgesel, trendyol nasıl büyüdü, trendyol alibaba, trendyol go uber, decacorn, türkiye'nin ilk decacorn'u, demet mutlu, e-ticaret, pazaryeri, türk girişimi, startup belgesel, iş belgeseli, rekabet kurulu trendyol, dolap, girişimcilik, ekonomi belgesel
```

## YouTube ayarları

- Kitle: Çocuklar için yapılmamıştır.
- Değiştirilmiş veya yapay içerik: Hayır. Görseller gerçekçi değil, illüstrasyon ve grafiktir; gerçek bir kişiyi bir şey yaparken göstermez. Gerçekçi bir klip eklenirse Evet işaretle.
- Kategori: Eğitim (alternatif: Bilim ve Teknoloji).
- Dil: Türkçe. Altyazı: `python scripts/subtitles.py` ile üretilen `out/trendyol.srt` (isimleri kontrol et).
- Bitiş ekranı: son 20 saniyeye abone ol ve bir sonraki video kartı (Getir belgeseli).
- Taslak uyarısı: bu sürümün sesi espeak-ng ile üretilmiş taslak sestir ve müzik yoktur. Yayından önce sesi edge-tts veya ElevenLabs ile yenile (README).

## Görsel, ses ve müzik lisansları

Bu dosya `teslim/trendyol_taslak_720p.mp4` taslağındaki her ses ve görsel parçanın nereden geldiğini listeler.
Taslakta dışarıdan alınmış görsel, fotoğraf, müzik ya da logo **yoktur**; hepsi bu projede üretildi.

## Görseller

| Sahneler | Kaynak | Lisans / not |
|---|---|---|
| 1, 3, 5, 6, 10, 12, 13, 14, 17, 19, 21, 22, 24, 26 | `scripts/charts.py` ile kendi verimizden çizilen grafik ve metin kartları | Projenin kendi eseri. Rakamların kaynakları `script/arastirma.md` içinde ve her grafiğin altında |
| 2, 4, 7, 8, 9, 11, 15, 16, 18, 20, 23, 25 | `scripts/illustrasyonlar.py` ile sıfırdan çizilen düz vektör illüstrasyonlar | Projenin kendi eseri. Gerçek kişi yüzü, logo, marka adı ya da gerçek bina yok; koliler ve uygulama ekranları genel şekildir, gerçek bir arayüz değildir |
| Yazı tipi | DejaVu Sans (matplotlib ile gelir) | Bitstream Vera / DejaVu lisansı: serbest kullanım, ticari dahil |

`visuals/ai/sahne_XX.png` eklenirse kurgu çizim yerine onu kullanır; o zaman bu tabloya görselin linkini ve lisansını ekle.

### Denenen ama kullanılamayan stok görsel kaynakları (15 Aralık 2026, Getir belgeseli sırasında; aynı ortam)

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

Web araması ile 15 Aralık 2026'da derlendi. Senaryodaki her rakam bu tablodan gelir.

| Tarih | Olay | Kaynak |
|---|---|---|
| 2010 | Trendyol İstanbul'da kuruluyor; kurucu Demet Mutlu. İngilizce Vikipedi Evren Üçok ve Begüm Tekin'i kurucu ortak olarak listeliyor | [Vikipedi: Trendyol](https://en.wikipedia.org/wiki/Trendyol), [Vikipedi: Demet Mutlu](https://en.wikipedia.org/wiki/Demet_Mutlu) |
| 2010 sonrası | Kısa süreli indirimli moda satışıyla (flash sale) başlıyor, sonra genel pazaryerine dönüşüyor (geçişin kesin yılı kaynaklarda net değil) | [Vikipedi](https://en.wikipedia.org/wiki/Trendyol), [Harvard D3](https://d3.harvard.edu/platform-digit/submission/trendyol-riding-the-wave-of-turkish-e-commerce-growth/) |
| İlk yıllar | Tiger Global, Kleiner Perkins ve EBRD yatırım yapıyor | [Vikipedi](https://en.wikipedia.org/wiki/Trendyol) |
| 2016 / 2018 | Dolap 2016'da kuruluyor, 2018'de Trendyol bünyesine katılıyor | [Vikipedi](https://en.wikipedia.org/wiki/Trendyol) |
| 2018 | Trendyol Express teslimat ağı kuruluyor | [Vikipedi](https://en.wikipedia.org/wiki/Trendyol) |
| Haziran 2018 | Alibaba kontrol hissesi için 728 milyon $ nakit anlaşması; para büyük ölçüde mevcut yatırımcıların hisselerine. Anlaşmanın şirkete biçtiği değer yaklaşık 750 milyon $ (tek kaynak, "basına yansıyan" diye anılıyor) | [Webrazzi, 30.07.2018](https://webrazzi.com/en/2018/07/30/the-long-awaited-answer-about-the-amount-of-alibabas-investment-in-trendyol/), [Global Venturing, 22.08.2018](https://globalventuring.com/blog/2018/08/22/alibaba-allots-substantial-capital-to-trendyol-investment/), [Daily Sabah, 30.06.2018](https://www.dailysabah.com/economy/2018/06/30/chinese-behemoth-alibaba-invests-in-turkish-e-commerce-startup) |
| 2021 | Alibaba 350 milyon $ sermaye artırımı | [Daily Sabah](https://dailysabah.com/business/tech/alibaba-invests-350m-in-capital-increase-to-turkeys-trendyol), [Invest in Türkiye](https://www.invest.gov.tr/en/news/news-from-turkey/pages/alibaba-raises-share-trendyol.aspx) |
| Ağustos 2021 | 1,5 milyar $ yatırım, 16,5 milyar $ değerleme; General Atlantic, SoftBank Vision Fund 2, ADQ, QIA, Princeville Capital. SoftBank'ın Türkiye'deki ilk yatırımı. Türkiye'nin ilk decacorn'u | [TechCrunch, 09.08.2021](https://techcrunch.com/2021/08/09/turkeys-first-decacorn-trendyol-raises-1-5b-at-a-16-5b-valuation), [General Atlantic](https://generalatlantic.com/media-article/trendyol-raises-1-5-billion-valuing-the-company-at-16-5-billion/), [Invest in Türkiye](https://www.invest.gov.tr/en/news/news-from-turkey/pages/trendyol-becomes-turkeys-first-decacorn.aspx) |
| 30 Mayıs 2022 | İlk yurt dışı ofisi Berlin'de; uygulama Almanya'da bir milyona yakın indirme (şirket açıklaması) | [Tech.eu](https://tech.eu/2022/05/30/trendyol-expands-germany-europe/), [Webrazzi](https://webrazzi.com/2022/05/30/berlin-ofisini-acan-trendyol-2023-yilinda-1-milyar-dolar-global-satis-hacmine-ulasmayi-hedefliyor/), [Cumhuriyet](https://www.cumhuriyet.com.tr/ekonomi/trendyol-ilk-yurt-disi-ofisini-berlinde-acti-1941107) |
| 26-27 Temmuz 2023 | Rekabet Kurulu 61.342.847 TL idari para cezası: algoritmaya müdahale ve satıcı verisiyle kendi perakende işine ve özel markalı ürünlerine avantaj. Ek yükümlülükler | [Rekabet Kurumu](https://www.rekabet.gov.tr/Dosya/dsm-nihai-karar-duyuru.pdf), [Webrazzi, 27.07.2023](https://webrazzi.com/2023/07/27/rekabet-kurumu-trendyola-61-milyon-tl-idari-para-cezasi-verdi/), [BloombergHT](https://www.bloomberght.com/rekabet-kurumu-ndan-trendyol-a-ceza-2335506) |
| Eylül 2023 | Alibaba, Trendyol üzerinden Türkiye'ye 2 milyar $ yatırım sözü | [SCMP](https://www.scmp.com/tech/big-tech/article/3234961/alibaba-pledges-invest-us2-billion-turkey-online-platform-trendyol-growth-gathers-steam), [TechNode, 19.09.2023](https://technode.com/2023/09/19/alibaba-to-inject-2-billion-into-its-turkish-unit-as-it-doubles-down-on-overseas-plans/) |
| 2023 sonu | Suudi Arabistan ve BAE'de hizmet başlıyor; Cenomi ile moda pazaryeri ortaklığı | [Daily Sabah](https://www.dailysabah.com/business/tech/turkish-trendyol-saudi-cenomi-form-fashion-platform-partnership-for-gulf), [Zawya](https://www.zawya.com/en/press-release/companies-news/cenomi-group-and-trendyol-form-strategic-partnership-for-joint-online-fashion-and-lifestyle-marketplace-in-the-gulf-xwk7srap) |
| Ekim 2024 | Suudi Arabistan'da ilk yılda 1 milyar $ satış hacmi (şirket açıklaması) | [The National, 16.10.2024](https://www.thenationalnews.com/future/technology/2024/10/16/trendyol-launches-turkeys-first-llm-and-accelerates-expansion-in-the-gulf) |
| Kasım 2024 | Körfez'e üç yılda 2 milyar $ yatırım planı | [AGBI, Kasım 2024](https://agbi.com/retail/2024/11/alibaba-backed-trendyol-plans-2bn-gulf-investment) |
| 6 Mayıs 2025 | Uber, Trendyol Go'nun %85'i için ~700 milyon $ nakit anlaşması. Trendyol Go 2024: 200 milyon+ sipariş, 2 milyar $ brüt sipariş hacmi (+%50), 90.000 restoran ve market, 19.000 kurye | [Bloomberg, 06.05.2025](https://www.bloomberg.com/news/articles/2025-05-06/uber-to-buy-700-million-stake-in-turkish-delivery-app-trendyol), [Investing.com](https://ng.investing.com/news/stock-market-news/uber-to-acquire-majority-stake-in-trendyol-go-for-700-million-93CH-1901339), [intellinews](https://www.intellinews.com/uber-to-pay-700mn-for-85-stake-in-turkey-delivery-unit-of-alibaba-s-trendyol-379707) |
| 17 Haziran 2025 | Uber Trendyol Go alımını tamamlıyor (gerçeğe uygun değer 697 milyon $) | [Uber 10-Q, Q2 2025](https://www.sec.gov/Archives/edgar/data/1543151/000154315125000023/uber-20250630.htm), [Uber 10-Q, Q3 2025](https://www.sec.gov/Archives/edgar/data/1543151/000154315125000033/uber-20250930.htm) |
| Şubat 2026 | Uber, Getir'in yemek işini 335 milyon $ nakitle almak için anlaşıyor | Getir belgeseli araştırması: Uber SEC 8-K ve basın bülteni (9 Şubat 2026) |

## Doğrulanamayanlar (senaryoda kullanılmadı)

- Şirketin bugünkü CEO'su: kaynaklar çelişiyor (Vikipedi Erdem İnan'ı CEO, Çağlayan Çetin'i başkan gösteriyor; bazı dizinler Demet Mutlu'yu hâlâ CEO olarak listeliyor).
- Alibaba'nın bugünkü hisse oranı: kaynaklarda %70 ile %86,5 arasında farklı rakamlar var.
- Kârlılık, toplam ciro ve 2025-2026 satış hacmi: güvenilir, resmi bir rakam bulunamadı.
- Pazaryerine geçişin kesin yılı.
- Rekabet Kurulu kararına itirazın sonucu.
- Almanya'daki güncel müşteri sayısı (yalnız Vikipedi'de: 2024'te yaklaşık 1,5 milyon).
