# Sahne listesi ve görsel promptları

Tek görsel dil: gerçekçi fotoğraf değil, illüstrasyon. Her yapay zeka promptunun sonuna aynı stil eki eklendi:

> editorial 2.5D illustration, muted navy and warm amber palette, soft film grain, cinematic lighting, clean shapes, no text, no logos, no brand names, 16:9

Üretilen görseli `visuals/ai/sahne_XX.png` adıyla kaydet. Grafik ve kart sahnelerini `scripts/charts.py` çizer.

| # | Bölüm | Tür | Ekranda | Prompt veya kaynak | Dosya |
|---|---|---|---|---|---|
| 1 | 0 | grafik | Değer sayacı 11,8 milyar $'a çıkıyor | Python grafiği: büyüyen sayı animasyonu | `visuals/charts/sahne_01.png` |
| 2 | 0 | grafik | Sayı çatlayıp 2,5'e düşüyor | Python grafiği, kırmızı vurgu | `visuals/charts/sahne_02.png` |
| 3 | 0 | ai | Kuryeli bir motosiklet gece boş bir caddede uzaklaşıyor | lone delivery scooter rider seen from behind riding into a foggy empty city street at night, long shadows + stil eki | `visuals/ai/sahne_03.png` |
| 4 | 0 | kart | Başlık kartı | ffmpeg ile metin kartı (drawtext) | `visuals/charts/sahne_04.png` |
| 5 | 1 | ai | Telefonda taksi çağırma arayüzü, harita üzerinde araç ikonları | smartphone screen showing a generic ride-hailing map with small car icons, Istanbul-like skyline in background + stil eki | `visuals/ai/sahne_05.png` |
| 6 | 1 | ai | Ampul anı: taksinin bagajında market poşeti | taxi trunk opening to reveal a grocery bag with bread and water bottles, playful idea moment + stil eki | `visuals/ai/sahne_06.png` |
| 7 | 1 | kart | Üç isim kartı (yüz yok) | Metin kartı: isim + unvan, siluet ikonları | `visuals/charts/sahne_07.png` |
| 8 | 1 | ai | Kamyonetten motosiklet ve bisiklete geçiş | split scene: a small delivery van fading out on the left, a fleet of scooters and bicycles appearing on the right + stil eki | `visuals/ai/sahne_08.png` |
| 9 | 1 | grafik | 2018 rakamları | Python: üç büyük sayı kartı (3M+, 60, ~600) | `visuals/charts/sahne_09.png` |
| 10 | 2 | ai | Mahalle arasında kepenkli küçük depo | small anonymous warehouse with a half-open shutter in a narrow residential street, warm light inside, shelves visible + stil eki | `visuals/ai/sahne_10.png` |
| 11 | 2 | ai | İçeride hızlı paketleme | top-down view of hands packing groceries into a bag at speed, motion blur, stopwatch floating above + stil eki | `visuals/ai/sahne_11.png` |
| 12 | 2 | grafik | Maliyet kalemleri | Python: sipariş başı maliyet çubuk diyagramı (etiketli, rakamsız temsili) | `visuals/charts/sahne_12.png` |
| 13 | 2 | ai | Yoğun mahalle haritası, sipariş noktaları | stylized top-down city map with dense glowing dots around a small hub, radius circle + stil eki | `visuals/ai/sahne_13.png` |
| 14 | 3 | ai | Boş sokaklar, kapılarda paketler | quiet residential street during lockdown, closed windows, grocery bags left at several doors + stil eki | `visuals/ai/sahne_14.png` |
| 15 | 3 | ai | Para yağmuru | banknotes raining slowly over a city skyline at dusk, surreal, calm + stil eki | `visuals/ai/sahne_15.png` |
| 16 | 3 | grafik | Değerleme grafiği 2,6 → 7,5 → 11,8 | Python çizgi grafik (kendi verin) | `visuals/charts/sahne_16.png` |
| 17 | 3 | ai | Unicorn metaforu | small origami unicorn standing on a stack of coins, soft spotlight + stil eki | `visuals/ai/sahne_17.png` |
| 18 | 4 | grafik | Haritada ülkeler yanıyor | Python veya basit SVG harita: TR, UK, NL, DE, FR, ES, IT, PT, US | `visuals/charts/sahne_18.png` |
| 19 | 4 | ai | Yağmurlu bir Avrupa şehrinde kurye | delivery rider in rain on a cobblestone European street, expensive storefronts, cold blue tones + stil eki | `visuals/ai/sahne_19.png` |
| 20 | 4 | ai | İki rakip kurye yan yana yarışıyor | two delivery scooters racing side by side, riders in plain unbranded jackets, dramatic angle + stil eki | `visuals/ai/sahne_20.png` |
| 21 | 4 | grafik | Gorillas: 3,1 → ~1,2 milyar $ | Python iki çubuk karşılaştırma | `visuals/charts/sahne_21.png` |
| 22 | 5 | grafik | Faiz oku yukarı | Python: temsili faiz eğrisi (gerçek veri istersen merkez bankası verisi indirilir) | `visuals/charts/sahne_22.png` |
| 23 | 5 | grafik | İngiltere 2022: 80 milyon £ ciro, 168 milyon £ zarar | Python iki çubuk | `visuals/charts/sahne_23.png` |
| 24 | 5 | ai | Kapanan depo kepengi | warehouse shutter coming down at night, single streetlight, empty street + stil eki | `visuals/ai/sahne_24.png` |
| 25 | 5 | grafik | Değerleme 11,8 → 2,5 | Python grafik, düşüş vurgusu | `visuals/charts/sahne_25.png` |
| 26 | 6 | grafik | Haritada ülkeler sönüyor, yalnız Türkiye kalıyor | Python/SVG harita animasyonu | `visuals/charts/sahne_26.png` |
| 27 | 6 | ai | İkiye bölünen kutu | a cardboard delivery box splitting cleanly into two halves, floating, studio background + stil eki | `visuals/ai/sahne_27.png` |
| 28 | 6 | ai | Mahkeme salonu (kimse görünmüyor) | empty London courtroom interior, wood panels, soft daylight, no people + stil eki | `visuals/ai/sahne_28.png` |
| 29 | 7 | grafik | Anlaşma şeması: yemek %100, market %15 | Python şema (kendi çizimin) | `visuals/charts/sahne_29.png` |
| 30 | 7 | ai | Gün batımında İstanbul üzerinde tek kurye | single delivery rider on a hill overlooking Istanbul-like skyline at sunset, reflective mood + stil eki | `visuals/ai/sahne_30.png` |
| 31 | 8 | grafik | Tüm grafik özet zaman çizelgesi | Python zaman çizelgesi | `visuals/charts/sahne_31.png` |
| 32 | 8 | kart | Abone ol kartı | Metin kartı | `visuals/charts/sahne_32.png` |

Kısa video klip istersen: 3, 11, 19 ve 30 numaralı görselleri bir görselden videoya aracıyla 4-5 saniyelik hareketli klibe çevir ve `visuals/clips/sahne_XX.mp4` olarak kaydet. Hareket promptu: `slow camera push-in, subtle motion, no new objects`. Klip yoksa `build_scenes.py` Ken Burns kullanır.
