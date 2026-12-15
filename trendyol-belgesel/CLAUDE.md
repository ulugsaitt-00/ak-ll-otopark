# trendyol-belgesel: proje kuralları

YouTube belgesel videosu. Türkçe, yüzsüz, yapay zeka destekli, 1920x1080, 30 fps, yaklaşık 9-10 dakika.
Senaryo ve araştırma bu projede yazıldı (15 Aralık 2026); hat getir-belgesel ile aynı.

## Dosyalar
- `script/senaryo.md`: seslendirme metni. Bölümler `### Bölüm N` başlıklı; `[köşeli parantez]` kurgu notudur, okunmaz.
- `script/bolumler/bolum_N.txt`: `scripts/bolumle.py` ile senaryodan üretilir. Elle düzeltme senaryoda yapılır.
- `script/sahneler.json`: 26 sahne (no, bölüm, tür, dosya, hareket, prompt). Kurgu sırası budur.
- `script/promptlar/sahne_XX.txt`: yapay zeka görsel promptları (stil eki dahil).
- `script/arastirma.md`: kaynaklı zaman çizelgesi. Senaryodaki her rakam buradan gelmeli.
- `visuals/ciz/`: `scripts/illustrasyonlar.py` ile çizilen özgün illüstrasyonlar (yapay zeka görseli yoksa kullanılır).
- `KAYNAKLAR_VE_LISANSLAR.md`: videodaki her görsel ve sesin kaynağı ve lisansı. Yeni dış görsel eklenince güncellenir.

## Kurallar
- Rakam değiştirmeden önce `script/arastirma.md` ile karşılaştır; doğrulanamayan bilgi senaryoya girmez.
- Gerçek kişilerin yüzü üretilmez (isim kartı ve siluet). Trendyol, Alibaba, Uber logoları ve arayüzleri çizdirilmez.
- Rekabet Kurulu kısmı kurulun kararı olarak aktarılır; itiraz sonucu doğrulanmadıkça söylenmez.
- Grafikler yapay zekayla değil `scripts/charts.py` ile kendi veriden çizilir. Renk: lacivert #1B2A41, amber #F2A541.
- API anahtarı yalnız `.env`'de durur; dosyaya yazılmaz, ekrana basılmaz.
- Ücretli hesap açma, kayıt ve ödeme kullanıcının kararıdır; gereken yerde durulur ve sorulur.
- Ses: her bölüm ayrı dosya, son karışım -14 LUFS, müzik anlatımın altında (~%12).
