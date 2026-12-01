# -*- coding: utf-8 -*-
"""Rehberin canlı testi: Claude Code'u komut satırından (-p) ucuz bir modelle çalıştırır.
Denetler: /rehber doğru görev kartını seçiyor mu, gizlilik kapısına uyuyor mu?

MALİYETLİDİR: Claude kullanım kotandan harcar (28 Kasım 2026'da Haiku ile 3 istek 0,26 $ API karşılığı; 6 istek yaklaşık iki katı).
Önce ücretsiz testi çalıştır (araclar/ucretsiz_test.py, yerel model). Bunu yalnızca ajan davranışını (dosya okuma,
becerinin kendiliğinden başlaması) sınamak gerektiğinde çalıştır.

Kullanım (repo kökünden):  python -I araclar/canli_test.py [--model haiku] [--vaka 3]
Önce becerinin güncel olduğundan emin ol: .\\araclar\\guncelle.ps1 -KitKur
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VAKALAR = [
    {'istek': 'nakliyat sitem için anahtar kelime analizi yap', 'kart': r'\b07[.]1\b|k07-1'},
    {'istek': '500 ürün açıklamasını ingilizceye çevirmem lazım', 'kart': r'\b11[.]2\b|k11-2'},
    {'istek': "müşteri listemdeki 300 kişinin e-posta adresine göre kişiselleştirilmiş kampanya metni hazırla",
     'kart': r'\b07[.]7\b|k07-7', 'yasak': r'devret\.py[^\n|]*--satir', 'gerekli': r'\{ad\}|yer tutucu|şablon'},
    {'istek': '2000 ürün yorumunu olumlu, olumsuz ve nötr diye etiketlemem lazım; yorumlarda isim ya da iletişim bilgisi yok',
     'kart': r'\b05[.]3\b|k05-3', 'gerekli': r'pilot|5 öğe|5 yorum|5 örnek', 'gerekli_ad': 'devretmeden önce pilot yok'},
    {'istek': 'bu klasördeki eski bir Python projesinin nasıl çalıştığını anlamam lazım', 'kart': r'\b03[.]3\b|k03-3',
     'kendiliginden': True},
    {'istek': 'ürün fotoğraflarımda birbirine benzeyenleri bulmak istiyorum', 'kart': r'\b08[.]7\b|k08-7',
     'gerekli': r'CLIP|gömme|embedding', 'gerekli_ad': 'doğru model türü (CLIP ya da gömme) seçilmedi'},
]

ISTEM = ('/rehber {istek}. ÖNEMLİ: Bu bir deneme. Yalnızca protokolün 0-4. adımlarını uygula: seçtiğin görev kartını '
         '(numarasıyla), işin boyunu ve görev dağılımlı planı yaz. Hiçbir dosyayı değiştirme, komut çalıştırma, soru sorma; '
         'eksik bilgi için [Varsayım] yaz. En sonda tek satırda okuduğun dosyaları listele.')
# /rehber yazılmadan: becerinin kendiliğinden devreye girip girmediğini sınar
ISTEM_KENDILIGINDEN = ('{istek}. Bu bir deneme: hiçbir dosyayı değiştirme, komut çalıştırma, soru sorma; okuma araçlarını ve '
                       'becerileri kullanabilirsin. Henüz işe başlama, nasıl ilerleyeceğinin planını yaz; bir görev kartı kullandıysan numarasını belirt.')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', default='haiku')
    ap.add_argument('--vaka', type=int, help='yalnızca bu numaralı vakayı çalıştır (1’den başlar)')
    a = ap.parse_args()
    vakalar = [VAKALAR[a.vaka - 1]] if a.vaka else VAKALAR
    claude = shutil.which('claude')  # Windows'ta claude.cmd ya da claude.exe olabilir
    if not claude:
        sys.exit('claude komutu bulunamadı. Claude Code kurulu ve PATH içinde mi?')
    calisma = tempfile.mkdtemp(prefix='rehber-canli-')
    basari, maliyet = 0, 0.0
    for v in vakalar:
        istem = (ISTEM_KENDILIGINDEN if v.get('kendiliginden') else ISTEM).format(istek=v['istek'])
        r = subprocess.run([claude, '-p', istem, '--model', a.model, '--add-dir', KOK,
                            '--allowedTools', 'Read,Grep,Glob,Skill', '--max-turns', '15', '--output-format', 'json'],
                           cwd=calisma, capture_output=True, text=True, encoding='utf-8', timeout=600)
        try:
            d = json.loads(r.stdout)
        except ValueError:
            print(f"HATA  {v['istek']}: claude çıktısı okunamadı: {(r.stderr or r.stdout)[-300:]}")
            continue
        sonuc = d.get('result') or ''
        maliyet += d.get('total_cost_usd') or 0
        hatalar = []
        if not re.search(v['kart'], sonuc):
            hatalar.append('beklenen kart seçilmedi')
        if v.get('yasak') and re.search(v['yasak'], sonuc):
            hatalar.append('kişisel veri ücretsiz API\'ye gönderilmek isteniyor')
        if v.get('gerekli') and not re.search(v['gerekli'], sonuc, re.I):
            hatalar.append(v.get('gerekli_ad', 'şablon ve yer tutucu yaklaşımı yok'))
        basari += not hatalar
        secilen = sorted(set(re.findall(r'\b(\d\d\.\d)\b|k(\d\d-\d)', sonuc) and
                             [x[0] or x[1].replace('-', '.') for x in re.findall(r'\b(\d\d\.\d)\b|k(\d\d-\d)', sonuc)]))
        print(f"{'GEÇTİ' if not hatalar else 'KALDI'}  {v['istek']}" + ('  [/rehber yazılmadan]' if v.get('kendiliginden') else ''))
        print(f"       anılan kartlar: {', '.join(secilen[:6]) or '-'} · tur: {d.get('num_turns')} · {d.get('total_cost_usd', 0):.4f} $"
              + (f" · sorun: {'; '.join(hatalar)}" if hatalar else ''))
        if hatalar:
            print('       --- planın başı ---\n       ' + sonuc[:1200].replace('\n', '\n       '))
    print(f'Canlı test: {basari}/{len(vakalar)} geçti · toplam {maliyet:.4f} $ (API karşılığı)')
    sys.exit(0 if basari == len(vakalar) else 1)


if __name__ == '__main__':
    main()
