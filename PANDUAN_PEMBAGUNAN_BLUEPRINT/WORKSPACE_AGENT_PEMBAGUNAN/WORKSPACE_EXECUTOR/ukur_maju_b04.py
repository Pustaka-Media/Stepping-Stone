# -*- coding: utf-8 -*-
"""ukur_maju_b04.py - mengukur rujukan internal maju per bab pada b04_brief_*.py."""
import glob
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RUJUK = re.compile(r"Bab (\d+) buku ini")
FRASA = "didefinisikan pada"

gabung = {}
for p in sorted(glob.glob(os.path.join(HERE, "b04_brief_*.py"))):
    spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for nb, sm in m.BRIEF.items():
        gabung.setdefault(nb, {}).update(sm)

for nb in sorted(gabung):
    cnt = []
    for huruf, f in sorted(gabung[nb].items()):
        for lab, v in f.items():
            for m in RUJUK.finditer(v):
                if int(m.group(1)) > nb:
                    ada = FRASA in v[max(0, m.start() - 70):m.end() + 25]
                    cnt.append("%s/%s->Bab%s%s" % (huruf, lab, m.group(1),
                                                   "" if ada else " [TANPA FRASA]"))
    if cnt:
        print("Bab %d: %d rujukan maju" % (nb, len(cnt)))
        for c in cnt:
            print("   ", c)
