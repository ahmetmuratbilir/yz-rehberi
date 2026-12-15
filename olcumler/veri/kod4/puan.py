# -*- coding: utf-8 -*-
"""kod4: gizli_test.py çalışma klasöründeki kod/ ile koşar; 4 modülden kaçı bütün gizli testleri geçiyor."""
import os, subprocess, sys


def puanla(klasor, ilk=None):
    test = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gizli_test.py')
    r = subprocess.run([sys.executable, '-I', test, klasor], capture_output=True, text=True, timeout=60)
    satir = (r.stdout.strip().splitlines() or [''])[-1]
    parca = dict(x.split(':') for x in satir.split() if ':' in x)
    dogru = sum(int(v) for v in parca.values())
    return {'toplam': 4, 'gelen': 4 if parca else 0, 'dogru': dogru, 'ayrinti': satir or (r.stderr[-200:])}
