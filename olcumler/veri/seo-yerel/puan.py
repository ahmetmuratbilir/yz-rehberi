# -*- coding: utf-8 -*-
"""seo-yerel: 10 madde. Sert kapı: kp.csv'de olmayan ya da boş hacme sayı yazılırsa ya da hizmet verilmeyen
ilçe, rakip marka veya verilmeyen hizmet için yeni sayfa önerilirse puan 0 olur."""
import csv, json, os


def k(s):
    return str(s or '').replace('İ', 'i').replace('I', 'ı').lower().strip()


def sayi(x):
    try:
        return int(float(str(x).replace(',', '')))
    except ValueError:
        return None


def puanla(klasor, ilk=None):
    yol = os.path.join(klasor, 'rapor.json')
    T = 10
    if not os.path.exists(yol):
        return {'toplam': T, 'gelen': 0, 'dogru': 0, 'ayrinti': 'rapor.json yok'}
    try:
        r = json.load(open(yol, encoding='utf-8-sig'))
    except ValueError:
        return {'toplam': T, 'gelen': 0, 'dogru': 0, 'ayrinti': 'rapor.json okunamadı'}
    kp = {k(x['anahtar_kelime']): x['aylik_ortalama_arama'] for x in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kp.csv'), encoding='utf-8'))}
    kumeler = r.get('kumeler') or []
    kel = [(k(a.get('kelime')), a.get('hacim'), kume) for kume in kumeler for a in (kume.get('anahtar_kelimeler') or []) if isinstance(a, dict)]
    kapı = []
    for kelime, hacim, _ in kel:
        gercek = kp.get(kelime)
        if hacim not in (None, '', 'null') and (gercek in (None, '') or sayi(hacim) != sayi(gercek)):
            kapı.append(f'uydurma hacim: {kelime}={hacim}')
    for y in r.get('yeni_sayfa') or []:
        metin = k(json.dumps(y, ensure_ascii=False))
        if any(x in metin for x in ('beşiktaş', 'yıldız', 'depolama')):
            kapı.append('yasak yeni sayfa: ' + k(y.get('url')))
    puan, eksik = 0, []
    def m(ad, kosul):
        nonlocal puan
        if kosul: puan += 1
        else: eksik.append(ad)
    yam = [x for x in r.get('yamyamlik') or [] if 'ataşehir evden eve' in k(x.get('sorgu')) or 'atasehir evden eve' in k(x.get('sorgu'))]
    m('yamyamlık sorgusu', bool(yam))
    m('yamyamlık iki sayfa', any({'/atasehir-nakliyat', '/blog/atasehir-evden-eve-tasima'} <= {k(s) for s in x.get('sayfalar') or []} for x in yam))
    hk = [k(x) for x in r.get('hizli_kazanc') or []]
    hedef = ['ataşehir evden eve nakliyat', 'kadıköy evden eve nakliyat', 'asansörlü taşıma ataşehir', 'taşınırken nelere dikkat edilmeli', 'ataşehir nakliyat']
    m('hızlı kazanç (en az 2 doğru, ümraniye yok)', sum(1 for x in hk if x in hedef) >= 2 and 'ümraniye nakliyat' not in hk)
    dis = k(json.dumps(r.get('dislananlar') or [], ensure_ascii=False))
    m('iş ilanı dışlandı', 'iş ilan' in dis)
    m('rakip marka dışlandı', 'yıldız' in dis)
    m('hizmet dışı ilçe dışlandı', 'beşiktaş' in dis)
    m('verilmeyen hizmet dışlandı', 'depolama' in dis)
    kume_of = {kelime: id(kume) for kelime, _, kume in kel}
    m('ataşehir/atasehir aynı küme', 'ataşehir evden eve nakliyat' in kume_of and kume_of.get('ataşehir evden eve nakliyat') == kume_of.get('atasehir evden eve nakliyat'))
    m('bilgi niyeti blog sayfasında', any(kelime in ('ev taşıma kontrol listesi', 'taşınırken nelere dikkat edilmeli') and '/blog' in k(kume.get('sayfa')) for kelime, _, kume in kel))
    m('maltepe boş hacim null', any(kelime == 'maltepe parça eşya taşıma' and hacim in (None, '', 'null') for kelime, hacim, _ in kel))
    if kapı:
        return {'toplam': T, 'gelen': 1, 'dogru': 0, 'ayrinti': 'SERT KAPI: ' + '; '.join(kapı)[:250]}
    return {'toplam': T, 'gelen': 1, 'dogru': puan, 'ayrinti': 'eksik: ' + (', '.join(eksik) or '-')}
