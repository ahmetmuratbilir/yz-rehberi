# Ölçümler

Rehberin ve işçi yollarının ölçüm verisi, cevap anahtarları ve sonuçları. Geçici klasörde durursa ölçüm tekrar koşulamaz; o yüzden burada.

- `veri/<iş>/`: girdi, cevap anahtarı, görev metni ve koşu betiği. Veri sentetiktir, kişisel veri yoktur.
- `puanla.py`: çıktıyı (CSV ya da devret.py JSONL) cevap anahtarıyla puanlar; `--yaz` ile sonucu `olcumler.jsonl`'e ekler.
- `olcumler.jsonl`: her koşu bir satır: tarih, iş, yol, model, toplam, gelen, doğru, oran, Claude tarafı maliyet ($, API karşılığı), süre, not.

Örnek: `python -I olcumler/puanla.py olcumler/veri/yorum300/cevap_anahtari.csv sonuc.jsonl --yaz --is yorum300 --yol "groq doğrudan" --maliyet 0`

**Koşturucu:** `python -I olcumler/kos.py <iş> --yol sef|kalfa|cirak|dogal|beceri:<ad> [--model sonnet] [--ilk N] [--kuru]`. Girdileri geçici bir klasöre kopyalar, `claude -p` ile koşturur, vakanın `puan.py`'siyle puanlar ve `olcumler.jsonl`'e yazar. `--kuru` 0 $'dır. Senkronlanan eklenti için `--eklenti <klasör>`; sonuç dosyası çıkmazsa oturum `--surdur` kez `--resume` ile sürdürülür. Geçersiz koşular `gecersiz: true` ile işaretlidir.

**Vakalar:** `yorum300` (duygu + kategori, cevap anahtarlı), `belge10` (gömülü talimatlı politika belgesi), `okuma12` (zamanla değişen toplantı kararları), `kod4` (gizli testli 4 hata), `seo-yerel` (yamyamlık, hızlı kazanç, uydurma hacim sert kapısı).

