# -*- coding: utf-8 -*-
"""İsteğe uyan görev kartını bulur; yönlendirme tablosunu modele okutmadan.

Kullanım (kök neresi olursa olsun):  python -I <kök>/araclar/bul.py "<kullanıcının isteği>"

Çıktı: puanı en yüksek 3 aday kart ve tam metinleri; kartı ayrıca okumaya gerek kalmaz. Aralarından anlamca en uygun olanı sen seç.
Eşleştirme sözcük köküyle yapılır (rehber_testi.py ile aynı puanlayıcı). 11 Aralık 2026 ölçümü, 21 görülmemiş istek:
doğru kart 21'inde ilk 3'te, ama yalnızca 14'ünde ilk sırada. Bu yüzden ilk sıraya değil, üç adayın anlamına bak.
İlk adayın puanı eşiğin altındaysa çıktı DÜŞÜK der: o zaman 00-dusunce-sistemi/yonlendirme.md tablosunu aç ve anlamca eşleştir.
"""
import os, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, 'araclar'))
import arsivle  # noqa: E402
from rehber_testi import puan  # noqa: E402

ESIK = 1.0  # en az bir tetikleyici ifadenin tamamı eşleşmeli; altı tabloya döner (rehber_testi.py BUL_ISTEKLER ile ölçülür)


def kart_metni(k):
    yol = os.path.join(KOK, 'dallar', k['dal'], 'GOREVLER.md')
    metin = open(yol, encoding='utf-8').read().split('<a id="raf"></a>')[0]
    parca = metin.split(f'<a id="{k["id"]}"></a>', 1)[1]
    return parca.split('<a id="', 1)[0].strip()


def bul(istek, n=3):
    kartlar = sorted(((puan(istek, k), k) for k in arsivle.gorevler()), key=lambda x: -x[0])
    return [(p, k) for p, k in kartlar[:n]]


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        print(__doc__); sys.exit(2)
    ilk = bul(' '.join(sys.argv[1:]))
    for p, k in ilk:
        print(f"{k['no']} · {k['baslik']} · Boy {k['boy'].split(';')[0].strip()} · puan {p:.1f} · dallar/{k['dal']}/GOREVLER.md#{k['id']}")
    p1 = ilk[0][0]
    if p1 < ESIK:
        print(f"DÜŞÜK (puan {p1:.1f} < {ESIK}): 00-dusunce-sistemi/yonlendirme.md tablosunu aç ve anlamca eşleştir.")
        return
    for p, k in ilk:
        if p > 0:
            print(f"\n===== aday {k['no']} · dallar/{k['dal']}/ (bağlantılar bu klasöre göre)\n{kart_metni(k)}")


if __name__ == '__main__':
    main()
