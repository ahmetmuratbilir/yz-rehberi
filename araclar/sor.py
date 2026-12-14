# -*- coding: utf-8 -*-
"""sor: basit bir işi Claude'u açmadan ücretsiz bir API'ye sorar (0 $, Pro kotası harcanmaz).

Kullanım:
  python -I sor.py "Türkiye'nin başkenti neresi?"
  python -I sor.py "Bu metni İngilizceye çevir" metin.txt
  python -I sor.py --uzun "Bu PDF notunu 5 maddede özetle" not.txt   (Gemini/Cohere öncelikli)
  python -I sor.py --saglayici gemini "Soru"   (sağlayıcıyı sen seçersin; yedeğe geçilmez)

Sağlayıcıyı devret.py seçer (groq > nvidia > gemini > cohere > openrouter); biri meşgulse sıradakine geçer.
Girdide e-posta, telefon, IBAN, TC no, kart no ya da anahtar varsa göndermez; isim ve adresi YAKALAYAMAZ,
gizli metni bu kısayolla gönderme. Cevap taslaktır: önemli işte kontrol et.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import devret  # noqa: E402

SISTEM_SORU = 'Soruyu ya da isteği kısa, doğru ve Türkçe cevapla. Emin değilsen bunu söyle.'


def main():
    argv = sys.argv[1:]
    uzun = '--uzun' in argv
    argv = [x for x in argv if x != '--uzun']
    saglayici = None
    if '--saglayici' in argv:  # sağlayıcıyı kullanıcı seçer (ör. YZ Mutfağı paneli); devret doğrular
        i = argv.index('--saglayici')
        saglayici = argv[i + 1] if i + 1 < len(argv) else None
        del argv[i:i + 2]
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__)
        return
    talimat, dosya = argv[0], (argv[1] if len(argv) > 1 else None)
    if uzun:  # uzun belge: Gemini ve Cohere öne
        devret.OTOMATIK_SIRA[:] = ['gemini', 'cohere'] + [x for x in devret.OTOMATIK_SIRA if x not in ('gemini', 'cohere')]
    if dosya:
        girdi = ['--gorev', talimat + ' Türkçe yaz.' if 'çevir' not in talimat.lower() else talimat, '--girdi', dosya]
    else:
        girdi = ['--gorev', SISTEM_SORU, '--metin', talimat]
    sys.argv = ['devret.py', 'gonder', '--max-token', '2048'] + (['--saglayici', saglayici] if saglayici else []) + girdi
    devret.main()


if __name__ == '__main__':
    main()
