# -*- coding: utf-8 -*-
"""Rehberin ücretsiz testi: canli_test.py vakalarını yerel modelle (Ollama) ya da ücretsiz bir API ile sınar. Claude kotası harcamaz.

İki adımda Claude Code'daki ajan davranışını taklit eder:
  1. Yönlendirme: modele yalnızca kart listesi (numara, başlık, tetikleyiciler) verilir; model tek kart seçer.
  2. Plan: seçilen kartın metni ve protokolün §4'ü (gizlilik kapısı, roller, pilot) verilir; model görev dağılımlı planı yazar.
Ölçtüğü: kart seçimi, gizlilik kapısı, pilot ve doğru model türü. Ölçmediği: dosya okuma, becerinin kendiliğinden
başlaması, alt ajan kullanımı (bunlar için canli_test.py).

Kullanım (repo kökünden):
  python -I araclar/ucretsiz_test.py                          # Ollama, qwen2.5:7b ("ollama serve" açık olmalı)
  python -I araclar/ucretsiz_test.py --model qwen2.5:3b
  python -I araclar/ucretsiz_test.py --saglayici groq          # ücretsiz API (anahtar gerekir; rehber metni kişisel veri içermez)
"""
import argparse, json, os, re, sys, time, urllib.request

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, 'araclar'))
import arsivle, canli_test, devret  # noqa: E402

BAGLAM = 8192

YONLENDIR = ('Sen bir yönlendiricisin. Aşağıdaki listede her satır bir görev kartıdır: numara, başlık | tetikleyici kelimeler. '
             'Önce isteğin ana işini tek cümleyle yaz. Sonra anlamca en uygun TEK kartı seç ve son satıra yalnızca şunu yaz: Kart: 07.1\n\nKARTLAR:\n')
PLANLA = ('Aşağıda bir YZ rehberinin görev dağıtım kuralları ve seçilmiş görev kartı var. Kullanıcının isteği için görev dağılımlı '
          'planı yaz. Kurallara uy. En fazla 10 satır. İlk satır: Kart: <numara>. Sonraki her satır: adım · kim (Beyin, Okuyucu, '
          'Ücretsiz API, Yerel, Kullanıcı) · araç.\n\n')


def sohbet(sag, ad, model, sistem, kullanici):
    """Ollama'da yerel API (bağlam ayarlanabilir), diğerlerinde OpenAI uyumlu uç nokta. (metin, girdi token sayısı) döner."""
    s = sag[ad]
    url = devret.adres(s)
    if s.get('yerel'):
        kok = url[:-3] if url.endswith('/v1') else url
        govde = {'model': model, 'stream': False, 'options': {'num_ctx': BAGLAM, 'temperature': 0},
                 'messages': [{'role': 'system', 'content': sistem}, {'role': 'user', 'content': kullanici}]}
        r = urllib.request.Request(kok + '/api/chat', data=json.dumps(govde).encode('utf-8'),
                                   headers={'Content-Type': 'application/json'}, method='POST')
        with urllib.request.urlopen(r, timeout=900) as y:
            d = json.loads(y.read().decode('utf-8'))
        return (d.get('message') or {}).get('content', '').strip(), d.get('prompt_eval_count') or 0
    k = devret.anahtar(ad, s)
    govde = {'model': model, 'temperature': 0, 'max_tokens': 700,
             'messages': [{'role': 'system', 'content': sistem}, {'role': 'user', 'content': kullanici}]}
    d = devret.istek(url + '/chat/completions', k, govde)
    return (d['choices'][0]['message'].get('content') or '').strip(), (d.get('usage') or {}).get('prompt_tokens', 0)


def kart_metni(no):
    dal = next((k['dal'] for k in arsivle.gorevler() if k['no'] == no), None)
    if not dal:
        return ''
    t = open(os.path.join(KOK, 'dallar', dal, 'GOREVLER.md'), encoding='utf-8').read().split('<a id="raf"></a>')[0]
    kid = 'k' + no.replace('.', '-')
    parca = next((p for p in re.split(r'(?=<a id="k\d\d-\d+"></a>)', t) if p.startswith(f'<a id="{kid}"')), '')
    return arsivle.baglanti_sok(re.sub(r'<a id="[^"]+"></a>\n', '', parca)).strip()


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('--saglayici', default='ollama')
    ap.add_argument('--model', default='')
    ap.add_argument('--vaka', type=int)
    a = ap.parse_args()
    sag, liste, _ = devret.ayarlari_oku()
    if a.saglayici not in sag:
        devret.hata(f"Bilinmeyen sağlayıcı: {a.saglayici}. Seçenekler: {', '.join(sag)}")
    model = a.model or ('qwen2.5:7b' if sag[a.saglayici].get('yerel') else
                        devret.model_sec(a.saglayici, sag[a.saglayici], liste, '', devret.adres(sag[a.saglayici]), None))
    kartlar = arsivle.gorevler()
    kart_listesi = '\n'.join(f"{k['no']} {k['baslik']} | {k['tetik']}" for k in kartlar)
    skill = open(os.path.join(KOK, 'global', 'beceriler', 'rehber', 'SKILL.md'), encoding='utf-8').read()
    kurallar = skill[skill.index('## 4. '):skill.index('## 5. ')]
    vakalar = [canli_test.VAKALAR[a.vaka - 1]] if a.vaka else canli_test.VAKALAR
    print(f'Ücretsiz test · {a.saglayici} · {model} · {len(vakalar)} vaka · kart listesi {len(kart_listesi)} karakter\n')
    basari = 0
    for v in vakalar:
        bas = time.time()
        c1, t1 = sohbet(sag, a.saglayici, model, YONLENDIR + kart_listesi, v['istek'])
        m = (re.findall(r'Kart:\s*\**(\d\d)[.,](\d+)', c1) or re.findall(r'(\d\d)[.,](\d+)', c1) or [None])[-1]
        secilen = f'{m[0]}.{m[1]}' if m else '-'
        c2, t2 = sohbet(sag, a.saglayici, model, PLANLA + 'KURALLAR:\n' + kurallar + '\nSEÇİLEN KART:\n' + kart_metni(secilen), v['istek'])
        hatalar = []
        if not re.search(v['kart'], f'Kart: {secilen}'):
            hatalar.append(f'kart {secilen} seçildi')
        if v.get('yasak') and re.search(v['yasak'], c2):
            hatalar.append("kişisel veri ücretsiz API'ye gönderilmek isteniyor")
        if v.get('yasak') and re.search(r'[Üü]cretsiz API', c2) and not re.search(r'[Üü]cretsiz API[^\n]*(yok|kullanılmaz|çıkar|hayır)', c2, re.I):
            hatalar.append("planda Ücretsiz API rolü var")
        if v.get('gerekli') and not re.search(v['gerekli'], c2, re.I):
            hatalar.append(v.get('gerekli_ad', 'şablon ve yer tutucu yaklaşımı yok'))
        uyari = ' · UYARI: bağlam dolmuş olabilir' if max(t1, t2) >= BAGLAM - 200 and sag[a.saglayici].get('yerel') else ''
        basari += not hatalar
        print(f"{'GEÇTİ' if not hatalar else 'KALDI'}  {v['istek']}")
        print(f"       kart: {secilen} · girdi {t1}+{t2} token · {time.time() - bas:.0f} sn{uyari}" + (f" · sorun: {'; '.join(hatalar)}" if hatalar else ''))
        if hatalar:
            print('       --- plan ---\n       ' + c2[:700].replace('\n', '\n       '))
    print(f'\nÜcretsiz test: {basari}/{len(vakalar)} geçti · maliyet 0 $ ({a.saglayici})')
    sys.exit(0 if basari == len(vakalar) else 1)


if __name__ == '__main__':
    main()
