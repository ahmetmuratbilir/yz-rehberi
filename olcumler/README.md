# Ölçümler

Rehberin ve işçi yollarının ölçüm verisi, cevap anahtarları ve sonuçları. Geçici klasörde durursa ölçüm tekrar koşulamaz; o yüzden burada.

- `veri/<iş>/`: girdi, cevap anahtarı, görev metni ve koşu betiği. Veri sentetiktir, kişisel veri yoktur.
- `puanla.py`: çıktıyı (CSV ya da devret.py JSONL) cevap anahtarıyla puanlar; `--yaz` ile sonucu `olcumler.jsonl`'e ekler.
- `olcumler.jsonl`: her koşu bir satır: tarih, iş, yol, model, toplam, gelen, doğru, oran, Claude tarafı maliyet ($, API karşılığı), süre, not.

Örnek: `python -I olcumler/puanla.py olcumler/veri/yorum300/cevap_anahtari.csv sonuc.jsonl --yaz --is yorum300 --yol "groq doğrudan" --maliyet 0`
