# -*- coding: utf-8 -*-
"""Rehberin yapısını sınar: kart alanları, bağlantılar ve tipik isteklerin doğru karta yönlenmesi.

Kullanım (repo kökünden):  python -I araclar/rehber_testi.py

Yönlendirme testi sözcük eşleşmesiyle çalışır. Bir YZ anlam yakınlığıyla eşleştirdiği için bu test bir alt sınırdır:
burada geçen istek YZ'de de büyük olasılıkla doğru karta gider. Kalan istek, tetikleyicilerin genişletilmesi gerektiğini gösterir.
"""
import glob, json, os, re, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, 'araclar'))
import arsivle  # noqa: E402

ALANLAR = ['Tetikleyiciler', 'Boy', 'Görev dağılımı', 'Adımlar', 'Araçlar', 'Çıktı', 'Kontrol']

ISTEKLER = [  # (kullanıcı isteği, beklenen kart)
    ("sitem google'da çıkmıyor, seo denetimi yapar mısın", '07.2'),
    ('nakliyat sitem için hangi kelimeleri hedeflemeliyim', '07.1'),
    ("şirket dokümanlarına göre cevap veren bir asistan istiyorum", '06.1'),
    ('her hafta aynı excel işini yapıyorum, bunu otomatikleştir', '04.1'),
    ('500 ürün adını toplu olarak kategoriye ayırmam lazım, ücretsiz api kullan', '05.3'),
    ('projede bir bug var, giriş sayfası çalışmıyor', '03.2'),
    ('yapay zeka öğrenmek istiyorum, nereden başlamalıyım', '01.1'),
    ('toplantı kaydını yazıya dök', '08.3'),
    ("markamın chatgpt'de görünmesini istiyorum", '07.5'),
    ('bu github reposunu kurayım mı, güvenli mi', '10.4'),
    ('müdürüme izin için resmi bir e-posta yaz', '11.1'),
    ('bu ürün açıklamalarını ingilizceye çevir', '11.2'),
    ('şu raporu madde madde özetle', '11.3'),
    ('satış excel dosyamı analiz et ve grafik çiz', '11.4'),
    ('yarınki toplantı için 10 slaytlık bir sunum hazırla', '11.5'),
    ('klasördeki fotoğrafları tarihe göre yeniden adlandıran bir script yaz', '11.7'),
    ('hangi laptop daha iyi, karşılaştır', '11.8'),
    ('müşteri listemdeki herkese kişiselleştirilmiş kampanya e-postası hazırla', '07.7'),
    ('bu kodu anla, proje nasıl çalışıyor', '03.3'),
    ('bu iş için hangi model daha uygun, encoder mı decoder mı', '05.1'),
    ('elimdeki verilerle bir tahmin modeli eğit', '02.4'),
    ('bunun için hazır bir mcp sunucusu var mı', '03.6'),
    ('kamera görüntüsündeki nesneleri tespit et', '08.5'),
    ('bu metni sese çevir, seslendirme yap', '08.6'),
    ('ürün fotoğraflarımda birbirine benzer görselleri bul', '08.7'),
    ('bu tablodaki isimleri ve telefonları anonimleştir', '10.5'),
    ('bu yazı yapay zeka ile mi yazılmış', '10.6'),
    ('iş ilanına göre özgeçmişimi güncelle', '11.9'),
    ('2000 ürün yorumunu olumlu, olumsuz ve nötr diye etiketlemem lazım', '05.3'),
    ('ürün fotoğraflarımda birbirine benzeyenleri bulmak istiyorum', '08.7'),
]

# bul.py için: ilk ayarlandığında (11 Aralık 2026) görülmemiş istekler. Ölçüt: doğru kart ilk 3 aday içinde mi.
BUL_ISTEKLER = [
    ("web sitem için hangi aramalarda öne çıkmalıyım, kelime listesi çıkar", {'07.1'}),
    ('pdf olarak taranmış faturalardaki tutarları okumam lazım', {'06.3'}),
    ('toplantı videosunun altyazısını çıkarır mısın', {'08.3'}),
    ('şu sözleşme taslağını ingilizceye tercüme et', {'11.2'}),
    ('her pazartesi satış tablosundan aynı özeti çıkarıyorum, bunu otomatik yapalım', {'04.1', '04.4'}),
    ('claude code çok pahalıya patlıyor, token tüketimini nasıl azaltırım', {'03.5'}),
    ('1500 ürün başlığını kategorilere ayır, bedava bir model kullan', {'05.3'}),
    ('öğrenci listesindeki isim ve tc numaralarını gizle', {'10.5'}),
    ('rakip nakliye firmalarının sitelerini incele, ne yapıyorlar', {'07.6'}),
    ('instagram için 15 saniyelik tanıtım videosu üret', {'08.4'}),
    ('bu github projesini indirip kurmadan önce zararlı mı bak', {'10.4'}),
    ('yöneticiye haftalık faaliyet sunumu hazırla, 8 slayt', {'11.5'}),
    ('şirket içi yönetmeliklere göre soru cevaplayan bot kur', {'06.1'}),
    ('iki laptop arasında hangisini almalıyım, fiyat performans', {'11.8'}),
    ('makine öğrenmesine sıfırdan başlamak istiyorum, nasıl ilerlemeliyim', {'01.1'}),
    ('landing sayfam için ürün tanıtım yazısı yaz, seo uyumlu olsun', {'07.3'}),
    ('kodda login sonrası beyaz ekran hatası alıyorum', {'03.2'}),
    ('bir makaledeki iddia gerçekten doğru mu, kaynak göster', {'02.1'}),
    ('ses dosyalarından konuşmacı metnini çıkar', {'08.3'}),
    ("müşteri yorumlarından oluşan csv'yi analiz edip grafikle", {'11.4'}),
    ('40 müşteri yorumunu etiketle, dış ajansla paylaşılacak kopyada kişisel veriler maskelensin, yöneticiye rapor yaz', {'10.5', '11.4'}),
    ("ER diyagramındaki tablo bağlantılarını netleştir, veritabanı şemasını PostgreSQL'de dene", {'03.2'}),
]


def kelimeler(metin):
    metin = metin.replace('İ', 'i').replace('I', 'ı').lower()
    return [k for k in re.split(r"[^a-zçğıöşü0-9]+", metin) if len(k) >= 3 or k in KISA]


KISA = {'er', 'db', 'ui', 'ux', 'ml', 'cv', 'qa', 'yz', 'ai', '3b', '3d'}  # anlamlı 2 harfli terimler


def eslesir(a, b):
    if len(a) < 3 or len(b) < 3:
        return a == b  # kısa terim yalnızca tam eşleşir; "er" "erken"e uymasın
    n = min(5, len(a), len(b))
    return a[:n] == b[:n]


def puan(istek, kart):
    ik = kelimeler(istek)
    toplam = 0.0
    for ifade in kart['tetik'].split(','):
        ks = kelimeler(ifade)
        if not ks:
            continue
        oran = sum(any(eslesir(k, x) for x in ik) for k in ks) / len(ks)
        if oran >= 0.5:
            toplam += oran
    return toplam


def baglantilari_denetle():
    dosyalar = ['AGENTS.md', 'CLAUDE.md', 'README.md', *glob.glob('00-dusunce-sistemi/*.md', root_dir=KOK),
                'dallar/KATALOG.md', *glob.glob('dallar/*/README.md', root_dir=KOK), *glob.glob('dallar/*/GOREVLER.md', root_dir=KOK),
                *glob.glob('dallar/*/*/KART.md', root_dir=KOK), *glob.glob('global/beceriler/*/SKILL.md', root_dir=KOK),
                *glob.glob('eklenti/*/README.md', root_dir=KOK)]
    bozuk = []
    for f in dosyalar:
        p = os.path.join(KOK, f)
        metin = re.sub(r'```.*?```', '', open(p, encoding='utf-8').read(), flags=re.S)
        for hedef in re.findall(r'\]\(([^)\s]+)\)', metin):
            if hedef.startswith(('http', 'mailto', '#')):
                continue
            yol, _, cip = hedef.partition('#')
            tam = os.path.normpath(os.path.join(os.path.dirname(p), yol))
            if not os.path.exists(tam):
                bozuk.append(f'{f} -> {hedef}')
            elif cip and tam.endswith('.md') and f'id="{cip}"' not in open(tam, encoding='utf-8').read():
                bozuk.append(f'{f} -> {hedef} (çapa yok)')
    return len(dosyalar), bozuk


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    kartlar = arsivle.gorevler()
    sorun = 0
    kimlik = [k['id'] for k in kartlar]
    if len(set(kimlik)) != len(kimlik):
        print('KALDI: yinelenen kart kimliği'); sorun += 1
    for d in sorted({k['dal'] for k in kartlar}):
        metin = open(os.path.join(KOK, 'dallar', d, 'GOREVLER.md'), encoding='utf-8').read()
        for parca in re.split(r'(?=<a id="k\d\d-\d+"></a>)', metin)[1:]:
            eksik = [a for a in ALANLAR if f'- **{a}:**' not in parca]
            if eksik:
                print(f"KALDI: {parca.splitlines()[1]} eksik alan: {', '.join(eksik)}"); sorun += 1
    print(f'Kartlar: {len(kartlar)} kart, alan denetimi ' + ('geçti' if not sorun else 'kaldı'))

    # Hiyerarşi: her repo ya bir kartta (Araçlar ya da Alternatifler) ya da dalının Raf bölümünde olmalı
    m = arsivle.oku()
    kartta = {ad.lower() for k in kartlar for ad in k['repolar'] + k['alternatifler']}
    raf = arsivle.raf_listesi()
    yetim = [r['ad'] for r in m['repolar'] if r['ad'].lower() not in kartta and r['ad'].lower() not in raf]
    bilinmeyen = sorted((kartta | set(raf)) - {r['ad'].lower() for r in m['repolar']})
    for ad in yetim[:20]:
        print('KALDI: ne kartta ne rafta', ad)
    for ad in bilinmeyen[:20]:
        print('KALDI: kartta ya da rafta geçiyor ama repolar.json içinde yok', ad)
    sorun += len(yetim) + len(bilinmeyen)
    print(f"Hiyerarşi: {len(m['repolar'])} repo · {len(kartta)} kartta · {len(raf)} rafta · {len(yetim)} açıkta")

    # Ölçüm kaynağı: her anahtar repolar.json'da olmalı, zorunlu alanlar dolu, dusur geçerli
    with open(arsivle.OLCUM_YOL, encoding='utf-8') as f:
        ham = {k: v for k, v in json.load(f).items() if not k.startswith('_')}
    adlar = {r['ad'].lower() for r in m['repolar']}
    olc_sorun = [f"{k}: repolar.json'da yok" for k in ham if k.lower() not in adlar]
    olc_sorun += [f"{k}: eksik {a}" for k, v in ham.items() for a in arsivle.OLCUM_ALAN if not v.get(a)]
    olc_sorun += [f"{k}: geçersiz dusur {v['dusur']}" for k, v in ham.items() if v.get('dusur') and v['dusur'] not in arsivle.DURUM_SIRA]
    for x in olc_sorun:
        print('KALDI: repo-olcum.json', x)
    sorun += len(olc_sorun)
    print(f"Ölçüm: {len(ham)} kayıt, {len(olc_sorun)} sorun")

    # Açık koşu kaydı: her vaka adı olcumler/veri altında olmalı ve özel olmamalı (özel vaka kaydı açık depoya girmez)
    veri = os.path.join(KOK, 'olcumler', 'veri')
    def _ozel_mi(d):
        try:
            with open(os.path.join(veri, d, 'is.json'), encoding='utf-8') as f:
                return bool(json.load(f).get('ozel'))
        except (OSError, ValueError):
            return False
    acik = {d for d in os.listdir(veri) if os.path.isdir(os.path.join(veri, d)) and not _ozel_mi(d)}
    with open(os.path.join(KOK, 'olcumler', 'olcumler.jsonl'), encoding='utf-8') as f:
        kosu = {json.loads(s)['is'].split('@')[0] for s in f if s.strip()}
    kosu_sorun = sorted(kosu - acik)
    for x in kosu_sorun:
        print('KALDI: olcumler.jsonl bilinmeyen ya da özel vaka', x)
    sorun += len(kosu_sorun)
    print(f"Koşu kaydı: {len(kosu)} vaka, {len(kosu_sorun)} sorun")

    n, bozuk = baglantilari_denetle()
    for b in bozuk[:20]:
        print('KALDI: bozuk bağlantı', b)
    print(f'Bağlantılar: {n} dosya, {len(bozuk)} bozuk')
    sorun += len(bozuk)

    dogru = 0
    for istek, beklenen in ISTEKLER:
        sirali = sorted(kartlar, key=lambda k: -puan(istek, k))
        ilk = sirali[0]['no'] if puan(istek, sirali[0]) > 0 else '-'
        ok = ilk == beklenen
        dogru += ok
        ilk3 = ', '.join(f"{k['no']}:{puan(istek, k):.1f}" for k in sirali[:3])
        print(f"{'GEÇTİ' if ok else 'KALDI'}  {istek}  → beklenen {beklenen}, bulunan {ilk}  ({ilk3})")
    print(f'Yönlendirme: {dogru}/{len(ISTEKLER)} istek doğru karta gitti')
    sorun += len(ISTEKLER) - dogru

    ilk3 = 0
    for istek, kabul in BUL_ISTEKLER:
        sirali = sorted(kartlar, key=lambda k: -puan(istek, k))[:3]
        if any(k['no'] in kabul for k in sirali) and puan(istek, sirali[0]) >= 1.0:
            ilk3 += 1
        else:
            print(f"KALDI  bul.py  {istek}  → beklenen {'/'.join(sorted(kabul))}, ilk 3: {', '.join(k['no'] for k in sirali)}")
    print(f'bul.py: {ilk3}/{len(BUL_ISTEKLER)} görülmemiş istekte doğru kart ilk 3 adayda')
    sorun += len(BUL_ISTEKLER) - ilk3
    sys.exit(1 if sorun else 0)


if __name__ == '__main__':
    main()
